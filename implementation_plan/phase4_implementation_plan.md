# Phase 4 Implementation Plan: Deterministic Scoring Engine & End-to-End Orchestrator

## Goal Description

Phases 1–3 built a rigorous, multi-stage evaluation pipeline that:
- Generates diverse, non-bland solution hypotheses (Stage 2)
- Discovers real competitors via DuckDuckGo (Stage 3)
- Attacks each candidate with an adversarial hostile critic (Stage 4)
- Validates a canonical, evidence-backed wedge (Stage 5)
- Scopes a tight solo-builder MVP (Stage 6)
- Evaluates distribution and monetization (Stage 7-8)

**Phase 4 closes the loop**: it adds the final two missing components that turn all those cached JSON artifacts into auditable, actionable, ranked decisions.

1. **`src/pipeline/decision.py` — Deterministic Scoring & Kill Gates (Stage 10):**
   Reads the cached outputs of all prior stages and computes a composite `OpportunityScore` purely in Python (no LLM scoring). Enforces hard programmatic kill gates before sorting. Outputs a `DecisionGate` record per candidate with status `rank | hold_for_evidence | rejected`.

2. **`src/pipeline/orchestrator.py` — End-to-End Pipeline Runner:**
   A single entry-point CLI that runs any cluster through all 8 stages in sequence (Stages 2–8 + Stage 10), using cached results wherever available. After scoring, generates two outputs:
   - **`data/pipeline_report.md`** — a human-readable ranked opportunity report.
   - **`data/pipeline_scores.csv`** — a machine-readable score table for analysis.

> [!NOTE]
> This phase does **not** use an LLM for scoring — scores are computed deterministically from variables already stored in the cached JSON artifacts. LLMs run only for stages that don't have a cache yet.

---

## User Review Required

> [!IMPORTANT]
> **Score Formula Calibration:** The multiplicative formula below is a hypothesis, not a validated formula. Weights, scale-mapping logic, and kill gate thresholds are configured as explicit Python constants (not baked into prompts), so they can be tuned without re-running model inference. Please review and adjust the weight table before approving.

> [!WARNING]
> **CPU Inference Latency:** Running the orchestrator with `--force` on a full cluster will invoke `gpt-oss:20b` for stages that lack cached output. On CPU, each LLM call takes 3–8 minutes. Running on a cluster with 4 hypotheses and no cache could take **30–60 minutes total**. Using cached outputs (default behavior) is near-instant.

> [!NOTE]
> **No new LLM prompts in this phase.** `decision.py` is 100% deterministic Python. The orchestrator only calls LLM stages if the cache file is absent or `--force` is passed.

---

## Open Questions

> [!IMPORTANT]
> **Weight table:** The proposed scoring weights below are a reasonable starting point based on the spec's formula guidance. Do you want to adjust any weights before implementation?

| Dimension | Proposed Weight | Mapped From |
|---|---|---|
| `wedge_strength` | 0.22 | `WedgeVerdict` enum → float |
| `evidence_confidence` | 0.18 | Competitor `confidence_basis` + critic evidence quality |
| `competition_risk` | 0.15 | `incumbent_absorption_risk` + `likely_saturation` |
| `buildability` | 0.15 | `estimated_days` (capped at 28 days) |
| `distribution_potential` | 0.12 | GTM `verdict` + `usage_frequency` + `search_intent` |
| `monetization_potential` | 0.10 | GTM `monetization_model` + `willingness_to_pay_evidence` |
| `commoditization_risk` | 0.08 | `commoditization_risk` from critic |

> [!IMPORTANT]
> **Kill gate thresholds:** Hard gates disqualify before scoring. Proposed defaults:
> - Critic verdict `reject` → **REJECTED** (already enforced in wedge.py)
> - Wedge verdict `no_wedge` → **REJECTED**
> - `estimated_days > 28` → **HOLD_FOR_EVIDENCE** (MVP oversize)
> - GTM verdict `weak` with no `willingness_to_pay_evidence` → **HOLD_FOR_EVIDENCE**
>
> Are these gates acceptable, or should any be stricter/more lenient?

---

## Proposed Changes

### Component 1: Deterministic Score Engine

#### [NEW] `src/pipeline/decision.py`

**Responsibilities:**
- Load all cached stage artifacts for a single `opportunity_id`
- Map enum values and string classifications to bounded `[0.0, 1.0]` float scores
- Apply hard kill gates before computing composite score
- Compute multiplicative `OpportunityScore`
- Preserve all component scores in `DecisionGate`
- Persist to `data/cache/decisions/{opp_id}.json`

**Score formula (implemented in Python, not LLM):**

```python
OpportunityScore = (
    wedge_strength           # 0.0–1.0
  * evidence_confidence      # 0.0–1.0
  * distribution_potential   # 0.0–1.0
  * monetization_potential   # 0.0–1.0
  * buildability             # 0.0–1.0
  * (1.0 - competition_risk) # inverted
  * (1.0 - commoditization_risk) # inverted

  # Weighted variant:
) * WEIGHT_SUM               # normalized so max possible score = 1.0
```

**Enum-to-float mappings (Python constants, tunable):**

```python
WEDGE_SCORE = {
    "credible_wedge":       1.0,
    "possible_but_unproven": 0.55,
    "no_wedge":             0.0,    # kill gate triggers before this
}

CRITIQUE_RISK = {
    "low":    0.15,
    "medium": 0.45,
    "high":   0.80,
}

GTM_SCORE = {
    "plausible":   1.0,
    "conditional": 0.65,
    "weak":        0.25,
    "unknown":     0.40,
}

FREQUENCY_SCORE = {
    "daily":      1.0,
    "weekly":     0.75,
    "monthly":    0.50,
    "occasional": 0.30,
    "one_time":   0.10,
    "unknown":    0.40,
}

INTENT_SCORE = {
    "transactional": 1.0,
    "utility":       0.80,
    "mixed":         0.60,
    "informational": 0.35,
    "unknown":       0.40,
}

SATURATION_PENALTY = {
    "low":     0.0,
    "medium":  0.35,
    "high":    0.70,
    "unknown": 0.30,
}

# Buildability: 1.0 at 5 days, 0.0 at 28+ days
def buildability_score(estimated_days: int) -> float:
    return max(0.0, min(1.0, 1.0 - (estimated_days - 5) / 23.0))
```

**Kill gates (checked in order, before scoring):**

```python
def apply_kill_gates(
    wedge: WedgeAssessment,
    critique: HostileCritique | None,
    mvp: MVPSpec | None,
    gtm: GTMPlan | None,
) -> tuple[DecisionStatus | None, list[str]]:
    reasons: list[str] = []
    # Gate 1: No defensible wedge
    if wedge.verdict == WedgeVerdict.NO_WEDGE:
        return DecisionStatus.REJECTED, [wedge.rejection_reason or "No wedge"]
    # Gate 2: MVP too large for solo builder
    if mvp and mvp.estimated_days > 28:
        reasons.append(f"MVP estimated at {mvp.estimated_days} days (> 4 weeks)")
        return DecisionStatus.HOLD_FOR_EVIDENCE, reasons
    # Gate 3: GTM weak with no WTP evidence
    if gtm and gtm.verdict == GTMVerdict.WEAK and not gtm.willingness_to_pay_evidence:
        reasons.append("GTM weak with no willingness-to-pay evidence")
        return DecisionStatus.HOLD_FOR_EVIDENCE, reasons
    return None, []   # no gate triggered → proceed to scoring
```

**`DecisionCacheDir`:** `data/cache/decisions/{opp_id}.json`

Add to `src/config.py`:
```python
DECISION_CACHE_DIR = CACHE_DIR / "decisions"
DECISION_CACHE_DIR.mkdir(parents=True, exist_ok=True)
```

**Updated `DecisionGate` schema** (already defined in `schema.py`, minor expansion):
```python
class DecisionGate(BaseModel):
    opportunity_id: str
    solution_name: str = ""       # NEW: for readable report
    cluster_id: int = 0           # NEW: for grouping
    status: DecisionStatus
    opportunity_score: float      # 0.0–1.0
    component_scores: dict[str, float] = Field(default_factory=dict)
    rejection_reasons: list[str] = Field(default_factory=list)
    wedge_verdict: str = ""       # NEW: readable summary
    gtm_verdict: str = ""         # NEW
    mvp_days: int = 0             # NEW
    scored_at: str = ""           # NEW: ISO timestamp
```

---

### Component 2: End-to-End Orchestrator

#### [NEW] `src/pipeline/orchestrator.py`

**Responsibilities:**
- Accept a `--cluster-id` argument (and optional `--force` flag)
- Load the `HypothesisSet` from `data/cache/hypotheses/cluster_{id}.json`
- For each hypothesis, run all stages in order (using cached output when available):
  1. Load or run `competitors.research_hypothesis` → `CompetitorResearch`
  2. Load or run `critique.critique_hypothesis` → `HostileCritique`
  3. Load or run `wedge.assess_wedge` → `WedgeAssessment`
  4. Load or run `mvp.design_mvp` → `MVPSpec | None`
  5. Load or run `gtm.evaluate_gtm` → `GTMPlan | None`
  6. Run `decision.score_opportunity` → `DecisionGate`
- Collect all `DecisionGate` records, sort by `opportunity_score` descending
- Generate `data/pipeline_report.md` and `data/pipeline_scores.csv`
- Print a summary table to stdout

**CLI usage:**
```powershell
# Run full pipeline on cluster 0 (uses cache by default)
.venv\Scripts\python -m src.pipeline.orchestrator --cluster-id 0

# Force re-run all stages (WARNING: triggers LLM calls, ~30-60 min on CPU)
.venv\Scripts\python -m src.pipeline.orchestrator --cluster-id 0 --force

# Run on multiple clusters
.venv\Scripts\python -m src.pipeline.orchestrator --cluster-id 0 1 2
```

**Report format — `data/pipeline_report.md`:**

```markdown
# MicroSaaS Lab — Ranked Opportunity Report (Pipeline v2)

Generated: 2026-10-10 | Model: gpt-oss:20b | Clusters: [0]

---

## #1 [RANK] SpecSync Extension  ★ 0.74
**Cluster:** OpenAPI Spec Generation & Synchronization  
**Archetype:** in_situ_devflow  
**Wedge:** credible_wedge | **GTM:** conditional | **Build:** 7 days

### Wedge Statement
> For Node.js/Express developers who need to sync OpenAPI specs to routes in VS Code,
> existing alternatives fail because Swagger Editor requires browser context-switching.
> This product provides live in-editor route generation without requiring manual file export.

### MVP (7 days)
- Core Workflow: On-save YAML parser → route stub generator
- Non-Features: Multi-tenancy, cloud hosting, custom UI editor
- Validation Experiment: CLI smoke test on 5 public repos

### Distribution & Monetization
- Channels: VS Code Marketplace, r/node
- First Experiment: Free publish + Loom video on r/node ($0, 4 days)
- Success Threshold: 20 installs in 7 days
- Model: Free OSS + paid team schema registry ($19/mo)

### Score Breakdown
| Dimension | Score |
|---|---|
| Wedge Strength | 1.00 |
| Evidence Confidence | 0.70 |
| Distribution Potential | 0.65 |
| Monetization Potential | 0.50 |
| Buildability | 0.87 |
| Competition Risk | 0.55 (inverted: 0.45) |
| Commoditization Risk | 0.45 (inverted: 0.55) |
| **Composite Score** | **0.74** |

---
## #2 [HOLD] ProxySpec — Hold for evidence...
```

---

### Component 3: New Tests

#### [NEW] `tests/test_pipeline_phase4.py`

Tests:
1. **`test_wedge_verdict_to_score_mapping`** — Verify `credible_wedge → 1.0`, `possible_but_unproven → 0.55`, `no_wedge → 0.0`.
2. **`test_kill_gate_no_wedge_rejected`** — Confirm `no_wedge` immediately produces `DecisionStatus.REJECTED`.
3. **`test_kill_gate_mvp_oversize`** — Confirm `estimated_days=30` triggers `HOLD_FOR_EVIDENCE`.
4. **`test_kill_gate_weak_gtm_no_wtp`** — Confirm GTM `weak` + no WTP evidence triggers `HOLD_FOR_EVIDENCE`.
5. **`test_score_ordering`** — Build two mock candidates, confirm higher-wedge scores rank first.
6. **`test_decision_gate_component_scores_preserved`** — Verify all 7 components are stored in `component_scores` dict.
7. **`test_orchestrator_loads_and_runs_from_cache`** — Run orchestrator on cluster 0 using existing cache, verify markdown report is generated without any LLM calls.

---

### Component 4: Config Addition

#### [MODIFY] `src/config.py`

Add `DECISION_CACHE_DIR`:
```python
DECISION_CACHE_DIR = CACHE_DIR / "decisions"
DECISION_CACHE_DIR.mkdir(parents=True, exist_ok=True)

PIPELINE_REPORT_MD_PATH = DATA_DIR / "pipeline_report.md"
PIPELINE_SCORES_CSV_PATH = DATA_DIR / "pipeline_scores.csv"
```

---

### Component 5: Schema Additions

#### [MODIFY] `src/pipeline/schema.py`

Expand `DecisionGate` with readable summary fields needed for report generation:
```python
class DecisionGate(BaseModel):
    opportunity_id: str
    solution_name: str = ""
    cluster_id: int = 0
    status: DecisionStatus
    opportunity_score: float
    component_scores: dict[str, float] = Field(default_factory=dict)
    rejection_reasons: list[str] = Field(default_factory=list)
    wedge_verdict: str = ""
    gtm_verdict: str = ""
    mvp_days: int = 0
    scored_at: str = ""
```

---

## Architecture & Data Flow

```mermaid
flowchart TD
    Hyp["data/cache/hypotheses/cluster_{N}.json\n(HypothesisSet)"]

    subgraph PerHypothesis["For each SolutionHypothesis in cluster"]
        S3["Stage 3: competitors.py\n→ CompetitorResearch"]
        S4["Stage 4: critique.py\n→ HostileCritique"]
        S5["Stage 5: wedge.py\n→ WedgeAssessment"]
        S6["Stage 6: mvp.py\n→ MVPSpec"]
        S7["Stage 7-8: gtm.py\n→ GTMPlan"]
        S10["Stage 10: decision.py\n→ DecisionGate (deterministic)"]
        S3 --> S4 --> S5 --> S6 & S7 --> S10
    end

    Hyp --> PerHypothesis

    KillGate{"Kill Gates\nno_wedge / oversize / weak_gtm"}
    S10 --> KillGate
    KillGate -->|"REJECTED"| Bin["Binned: no report entry"]
    KillGate -->|"HOLD"| Hold["Hold entry (no score)"]
    KillGate -->|"RANK"| Score["Composite score computed"]

    Collect["Collect all DecisionGates\nSort by score desc"]
    Score --> Collect
    Hold --> Collect

    Collect --> MD["data/pipeline_report.md\nhuman-readable"]
    Collect --> CSV["data/pipeline_scores.csv\nmachine-readable"]
    Collect --> Stdout["Console summary table"]
```

---

## File Summary

| File | Type | Status |
|---|---|---|
| `src/pipeline/decision.py` | Deterministic scorer | **NEW** |
| `src/pipeline/orchestrator.py` | End-to-end runner | **NEW** |
| `src/pipeline/schema.py` | `DecisionGate` expansion | **MODIFY** |
| `src/config.py` | Add `DECISION_CACHE_DIR`, report paths | **MODIFY** |
| `tests/test_pipeline_phase4.py` | 7 new tests | **NEW** |

**No LLM calls in `decision.py` or `orchestrator.py`** (scores are purely deterministic).

---

## Verification Plan

### Automated Tests

Run Phase 4 tests in isolation:
```powershell
.venv\Scripts\python -m unittest tests/test_pipeline_phase4.py -v
```

Run entire test suite (all 25 tests expected to pass):
```powershell
.venv\Scripts\python -m unittest discover tests
```

### Manual Verification

1. **Run orchestrator on Cluster 0 (cached only — instant):**
```powershell
.venv\Scripts\python -m src.pipeline.orchestrator --cluster-id 0
```
- Verify `data/pipeline_report.md` is created.
- Verify `data/pipeline_scores.csv` has 4 rows (one per hypothesis).
- Verify each row has `opportunity_score`, all 7 `component_scores`, and a `status`.
- Verify candidates are sorted by score descending.
- Confirm at least one `REJECTED` or `HOLD_FOR_EVIDENCE` candidate (not all ranked).

2. **Inspect score breakdown:**
   - Open `data/pipeline_report.md` and confirm each ranked candidate shows a table of all 7 component scores.
   - Confirm no LLM-assigned scores appear (all numeric values traceable to stored enum values).

3. **Run with `--force` on a single hypothesis (optional, triggers LLM):**
```powershell
.venv\Scripts\python -m src.pipeline.orchestrator --cluster-id 0 --force
```
> [!WARNING]
> This will call `gpt-oss:20b` for each stage without cached output. On CPU (~100% usage) this may take 30–60 minutes.
