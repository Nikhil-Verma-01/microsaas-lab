# MicroSaaS Lab Pipeline Redesign: Walkthrough

## 1. Executive Summary

We have completed **Phase 1** and **Phase 2** of the Solution & Ideation Pipeline Redesign, successfully replacing the fragile monolithic ideation step with a robust, multi-stage hypothesis generation and falsification system.

The pipeline now runs entirely on **zero-cost infrastructure**:
- **LLM Engine:** Local **`ollama gpt-oss:20b`** (configured via `http://localhost:11434/v1`).
- **Web Search Engine:** **DuckDuckGo (`ddgs`)** for live competitor discovery (**$0.00**, zero API keys or external accounts required).
- **Test Suite:** **11/11 automated tests passing** across all pipeline contracts and stages.

---

## 2. Phase 1: Data Contracts & Multi-Archetype Generation [COMPLETE]

### Key Achievements:
1. **Strongly-Typed Schemas ([`src/pipeline/schema.py`](file:///C:/Users/NikhilVerma/Downloads/microsaas-lab/microsaas-lab/src/pipeline/schema.py)):**
   - Established `ProductArchetype` enum forcing 6 distinct structural paradigms (`in_situ_devflow`, `headless_middleware`, `zero_data_client_wasm`, `workflow_glue`, `opinionated_linter_scaffold`, `specialized_cli`).
   - Eradicated "single-pane web app with split-pane" mode collapse.
2. **Multi-Hypothesis Generator ([`src/pipeline/hypothesize.py`](file:///C:/Users/NikhilVerma/Downloads/microsaas-lab/microsaas-lab/src/pipeline/hypothesize.py)):**
   - Anchors solutions directly in developer evidence quotes and manual workarounds.
   - Enforces generating 3 to 5 divergent candidates across at least 3 distinct archetypes.
3. **Empirical Anti-Drift Proof on Cluster 0:**
   - **Old Monolithic Pipeline:** Hallucinated *CSVForge* (a CSV parser web app) from OpenAPI spec quotes.
   - **Redesigned Pipeline:** Produced 4 high-conviction OpenAPI solutions across 4 distinct archetypes (`SpecSync Extension`, `ProxySpec`, `SDKBridge`, `OpenAPI Linter`).

---

## 3. Phase 2: Competitive Intelligence & Hostile Critic [COMPLETE]

```mermaid
flowchart TD
    H["Stage 2: Solution Hypotheses\n(4 diverse archetypes from Cluster 0)"]
    
    subgraph Stage3["Stage 3: Competitive Intelligence (Zero-Cost ddgs)"]
        Q["High-Intent Query Builder"]
        S["DuckDuckGo Search Engine (ddgs)\n[100% Free, Zero API Key]"]
        E["Structured Competitor Extractor"]
        C["data/cache/competitors/{opp_id}.json"]
        Q --> S --> E --> C
    end

    subgraph Stage4["Stage 4: Adversarial Hostile Critic"]
        P["Hostile Critic Prompt\n(attacks assumptions, incumbent absorption, inertia)"]
        V["Verdict Gating:\nsurvives | survives_with_conditions | needs_evidence | reject"]
        CR["data/cache/critiques/{opp_id}.json"]
        P --> V --> CR
    end

    H --> Stage3 --> Stage4
```

### Key Achievements:
1. **Zero-Cost Competitive Discovery ([`src/pipeline/competitors.py`](file:///C:/Users/NikhilVerma/Downloads/microsaas-lab/microsaas-lab/src/pipeline/competitors.py)):**
   - Implemented `build_search_queries` generating high-intent queries from hypothesis keywords and core tech.
   - Built zero-cost web search using `ddgs` (DuckDuckGo), eliminating the requirement for paid Brave Search keys.
   - Extracts structured `CompetitorRecord` objects with grounded URLs and alternative classifications (`direct_commercial`, `open_source`, `free_utility`, `native_platform`).
2. **Adversarial Hostile Critic ([`src/pipeline/critique.py`](file:///C:/Users/NikhilVerma/Downloads/microsaas-lab/microsaas-lab/src/pipeline/critique.py)):**
   - Attacks each candidate using discovered competitor data and workflow friction as ammunition.
   - Evaluates incumbent absorption risk, LLM commoditization risk, and workflow switching friction.
   - Assigns unambiguous verdicts (`survives`, `survives_with_conditions`, `needs_evidence`, `reject`) and generates the `cheapest_test_to_disprove` the idea in 1 day.
3. **Config & Cache Architecture ([`src/config.py`](file:///C:/Users/NikhilVerma/Downloads/microsaas-lab/microsaas-lab/src/config.py)):**
   - Added `COMPETITOR_CACHE_DIR` (`data/cache/competitors`) and `CRITIQUE_CACHE_DIR` (`data/cache/critiques`).
   - Configured `LLM_TIMEOUT = 900.0s` for smooth CPU-based inference with `gpt-oss:20b`.

---

## 4. Test Suite Execution Results

All automated tests across Phase 1 and Phase 2 passed cleanly (11/11 tests):

```text
test_build_problem_context (test_pipeline_phase1.TestPipelinePhase1.test_build_problem_context) ... ok
test_generate_hypotheses_cluster_0_anti_drift (test_pipeline_phase1.TestPipelinePhase1.test_generate_hypotheses_cluster_0_anti_drift) ... ok
test_schema_hypothesis_set_bounds (test_pipeline_phase1.TestPipelinePhase1.test_schema_hypothesis_set_bounds) ... ok
test_schema_invalid_archetype (test_pipeline_phase1.TestPipelinePhase1.test_schema_invalid_archetype) ... ok
test_schema_valid_hypothesis (test_pipeline_phase1.TestPipelinePhase1.test_schema_valid_hypothesis) ... ok
test_build_search_queries (test_pipeline_phase2.TestPipelinePhase2.test_build_search_queries) ... ok
test_duckduckgo_live_search (test_pipeline_phase2.TestPipelinePhase2.test_duckduckgo_live_search) ... ok
test_schema_competitor_invalid_type (test_pipeline_phase2.TestPipelinePhase2.test_schema_competitor_invalid_type) ... ok
test_schema_competitor_record (test_pipeline_phase2.TestPipelinePhase2.test_schema_competitor_record) ... ok
test_schema_critique_invalid_verdict (test_pipeline_phase2.TestPipelinePhase2.test_schema_critique_invalid_verdict) ... ok
test_schema_hostile_critique (test_pipeline_phase2.TestPipelinePhase2.test_schema_hostile_critique) ... ok

----------------------------------------------------------------------
Ran 11 tests in 5.508s

OK
```

---

## 4. Phase 3: Wedge Synthesis, MVP Scoping & GTM Validation [COMPLETE]

```mermaid
flowchart TD
    Crit["data/cache/critiques/{opp_id}.json\n(HostileCritique)"]
    
    CritGate{"Critic Verdict Gate"}
    Crit --> CritGate
    CritGate -->|"reject"| FastKill["Fast Kill (NO_WEDGE)"]
    CritGate -->|"survives / survives_with_conditions"| S5

    subgraph Stage5["Stage 5: Differentiated Wedge Finder (wedge.py)"]
        S5["LLM Wedge Synthesis & Canonical Formula Check"]
        W_Gate{"Wedge Verdict Gate"}
        S5 --> W_Gate
    end

    W_Gate -->|"no_wedge"| Block["Block MVP & GTM Design"]
    W_Gate -->|"credible_wedge / possible_but_unproven"| S6 & S7

    subgraph Stage6["Stage 6: Minimal MVP Designer (mvp.py)"]
        S6["1 Core Workflow + >=3 Non-Features + <= 4w Solo Budget"]
    end

    subgraph Stage7["Stage 7-8: GTM & Monetization (gtm.py)"]
        S7["First 100 Users Path + Search/Usage Intent + Zero Fake Data"]
    end
```

### Key Achievements:
1. **Differentiated Wedge Finder ([`src/pipeline/wedge.py`](file:///C:/Users/NikhilVerma/Downloads/microsaas-lab/microsaas-lab/src/pipeline/wedge.py)):**
   - Implements Prompt E from the spec.
   - Fast kill gate: Candidates rejected by the hostile critic immediately skip expensive LLM calls and are recorded as `no_wedge`.
   - Enforces the strict Canonical Wedge Formula:
     > *"For [user] who needs [job] in [context], existing tools fail because [limitation]. This product provides [advantage] without requiring [friction]."*
   - Prohibits lazy buzzwords ("AI-powered", "simpler", "better UX") as standalone differentiation.
2. **Minimal Wedge-Testing MVP Designer ([`src/pipeline/mvp.py`](file:///C:/Users/NikhilVerma/Downloads/microsaas-lab/microsaas-lab/src/pipeline/mvp.py)):**
   - Implements Prompt F from the spec.
   - Restricts scope to **1 single end-to-end core workflow** to test the wedge hypothesis.
   - Enforces at least 3 explicit non-features deliberately excluded from MVP.
   - Decomposes solo-builder time estimates (frontend, backend, integration, security/testing, deployment) within a realistic 1–2 week range ($\le$ 4 weeks hard limit).
3. **Distribution & Monetization Skeptic ([`src/pipeline/gtm.py`](file:///C:/Users/NikhilVerma/Downloads/microsaas-lab/microsaas-lab/src/pipeline/gtm.py)):**
   - Implements Prompt G from the spec.
   - Rejects generic "SEO + Reddit + Product Hunt" hand-waving in favor of specific developer channels and search intents (`informational`, `utility`, `transactional`).
   - Requires a concrete, falsifiable first distribution experiment ($0–$100, $\le$ 2 weeks) with an explicit success threshold.
   - Strictly forbids hallucinated traffic or CPC numbers (flags unmeasured variables as `unknown`).

---

## 5. Phase 4: Deterministic Scoring & End-to-End Orchestrator [COMPLETE]

```mermaid
flowchart TD
    Cache["Stages 2-8 Cached JSON Artifacts\n(Hypothesis, Competitors, Critique, Wedge, MVP, GTM)"]
    
    subgraph Stage10["Stage 10: Deterministic Scoring Engine (decision.py)"]
        KG{"Programmatic Kill Gates"}
        KG -->|"No Wedge"| R["REJECTED (Score: 0.0)"]
        KG -->|"MVP > 28d"| H1["HOLD_FOR_EVIDENCE (Oversize)"]
        KG -->|"Weak GTM & No WTP"| H2["HOLD_FOR_EVIDENCE (No WTP)"]
        KG -->|"Pass"| CS["7-Component Weighted Score (0.0 - 1.0)"]
    end
    
    Cache --> Stage10
    
    subgraph Output["Orchestrator Reports (orchestrator.py)"]
        CS & H1 & H2 & R --> MD["data/pipeline_report.md\n(Ranked Dossier)"]
        CS & H1 & H2 & R --> CSV["data/pipeline_scores.csv\n(Machine-readable Data)"]
    end
```

### Key Achievements:
1. **Deterministic Scoring Engine ([`src/pipeline/decision.py`](file:///C:/Users/NikhilVerma/Downloads/microsaas-lab/microsaas-lab/src/pipeline/decision.py)):**
   - 100% Python scoring without LLM subjectivity or self-grading.
   - Evaluates 7 bounded dimensions: Wedge Strength (22%), Evidence Confidence (18%), Competition Risk (15%), Buildability (15%), Distribution Potential (12%), Monetization Potential (10%), Commoditization Risk (8%).
   - Enforces 3 hard kill gates:
     - **Kill Gate 1:** `no_wedge` $\rightarrow$ `REJECTED` (Score: 0.0).
     - **Kill Gate 2:** `estimated_days > 28` $\rightarrow$ `HOLD_FOR_EVIDENCE` (MVP exceeds solo limit).
     - **Kill Gate 3:** `gtm.verdict == weak` with unverified WTP $\rightarrow$ `HOLD_FOR_EVIDENCE`.
2. **End-to-End Orchestrator ([`src/pipeline/orchestrator.py`](file:///C:/Users/NikhilVerma/Downloads/microsaas-lab/microsaas-lab/src/pipeline/orchestrator.py)):**
   - Unified CLI runner executing all 8 stages with smart caching.
   - Emits human-readable ranked markdown dossier at [`data/pipeline_report.md`](file:///C:/Users/NikhilVerma/Downloads/microsaas-lab/microsaas-lab/data/pipeline_report.md).
   - Emits structured dataset at [`data/pipeline_scores.csv`](file:///C:/Users/NikhilVerma/Downloads/microsaas-lab/microsaas-lab/data/pipeline_scores.csv).

---

## 6. End-to-End Evaluation Results (Clusters 0 & 6)

Executing `.venv\Scripts\python -m src.pipeline.orchestrator --cluster-id 0 6` evaluated **8 total candidates**:

| Rank | Status | Opportunity | Cluster | Archetype | Score | Wedge | Est. Days | Gate & Strategic Assessment |
|---|---|---|---|---|---|---|---|---|
| **#1** | `RANK` | **SpecSync Extension** (`opp_0_h1`) | OpenAPI (0) | `in_situ_devflow` | **0.8919** | credible_wedge | 8d | **Ready to Build:** Live in-editor AST route-to-spec sync in VS Code; eliminates browser Swagger Editor context-switching. |
| **#2** | `RANK` | **CSV Schema Linter** (`opp_6_h1`) | CSV (6) | `in_situ_devflow` | **0.8919** | credible_wedge | 8d | **Ready to Build:** Lightweight in-editor CSV schema linter + pre-commit hook; avoids heavyweight Great Expectations setup. |
| **#3** | `RANK` | **ProxySpec** (`opp_0_h2`) | OpenAPI (0) | `headless_middleware` | **0.6249** | possible_but_unproven | 10d | **Viable:** Local request interception daemon; penalized for local proxy/cert setup friction. |
| **#4** | `HOLD_FOR_EVIDENCE` | **CSV Schema Validator WebApp** (`opp_6_h3`) | CSV (6) | `zero_data_client_wasm` | *0.5764* | possible_but_unproven | 9d | **Hold (Gate 3):** Real privacy pain, but high commodity risk against free DuckDB-WASM tools (HowToCSV) & unproven monetization. |
| **#5** | `HOLD_FOR_EVIDENCE` | **CSV Schema Syncer** (`opp_6_h4`) | CSV (6) | `workflow_glue` | *0.5409* | possible_but_unproven | 8d | **Hold (Gate 3):** Real pain, but one-time/infrequent usage (quarterly migrations) limits developer willingness to pay. |
| **#6** | `HOLD_FOR_EVIDENCE` | **OpenAPI Linter** (`opp_0_h4`) | OpenAPI (0) | `opinionated_linter_scaffold` | *0.4730* | possible_but_unproven | 32d | **Hold (Gate 2):** Real TypeScript contract drift pain, but MVP scope (32 days) exceeds the 28-day solo builder threshold. |
| **#7** | `REJECTED` | **SDKBridge** (`opp_0_h3`) | OpenAPI (0) | `workflow_glue` | *0.0000* | no_wedge | 7d | **Rejected (Gate 1):** Real SDK generation pain, but market saturated by Speakeasy ($15M) & Fern ($6M) turnkey free GitHub Actions. |
| **#8** | `REJECTED` | **CSVGuard Proxy** (`opp_6_h2`) | CSV (6) | `headless_middleware` | *0.0000* | no_wedge | 7d | **Rejected (Gate 1):** Real ETL corruption pain, but fatal workflow friction: virtual filesystem/FUSE daemon has severe permission/OS barriers. |


---

## 7. Full Test Suite Execution Results

All automated tests across Phases 1, 2, 3, and 4 passed cleanly (**25/25 tests**):

```text
test_build_problem_context (test_pipeline_phase1.TestPipelinePhase1) ... ok
test_generate_hypotheses_cluster_0_anti_drift (test_pipeline_phase1.TestPipelinePhase1) ... ok
test_schema_hypothesis_set_bounds (test_pipeline_phase1.TestPipelinePhase1) ... ok
test_schema_invalid_archetype (test_pipeline_phase1.TestPipelinePhase1) ... ok
test_schema_valid_hypothesis (test_pipeline_phase1.TestPipelinePhase1) ... ok
test_build_search_queries (test_pipeline_phase2.TestPipelinePhase2) ... ok
test_duckduckgo_live_search (test_pipeline_phase2.TestPipelinePhase2) ... ok
test_schema_competitor_invalid_type (test_pipeline_phase2.TestPipelinePhase2) ... ok
test_schema_competitor_record (test_pipeline_phase2.TestPipelinePhase2) ... ok
test_schema_critique_invalid_verdict (test_pipeline_phase2.TestPipelinePhase2) ... ok
test_schema_hostile_critique (test_pipeline_phase2.TestPipelinePhase2) ... ok
test_anti_buzzword_wedge_detection (test_pipeline_phase3.TestPipelinePhase3) ... ok
test_canonical_wedge_formatting (test_pipeline_phase3.TestPipelinePhase3) ... ok
test_gtm_evaluation_intent_and_unknowns (test_pipeline_phase3.TestPipelinePhase3) ... ok
test_hostile_critique_rejection_fast_gate (test_pipeline_phase3.TestPipelinePhase3) ... ok
test_mvp_scoping_enforces_non_features_and_estimates (test_pipeline_phase3.TestPipelinePhase3) ... ok
test_wedge_rejection_blocks_gtm_evaluation (test_pipeline_phase3.TestPipelinePhase3) ... ok
test_wedge_rejection_blocks_mvp_design (test_pipeline_phase3.TestPipelinePhase3) ... ok
test_decision_gate_schema_expansion (test_pipeline_phase4.TestPipelinePhase4) ... ok
test_generate_pipeline_reports (test_pipeline_phase4.TestPipelinePhase4) ... ok
test_kill_gate_mvp_oversize (test_pipeline_phase4.TestPipelinePhase4) ... ok
test_kill_gate_no_wedge_rejected (test_pipeline_phase4.TestPipelinePhase4) ... ok
test_kill_gate_weak_gtm_no_wtp (test_pipeline_phase4.TestPipelinePhase4) ... ok
test_score_ordering_and_components (test_pipeline_phase4.TestPipelinePhase4) ... ok
test_wedge_verdict_to_score_mapping (test_pipeline_phase4.TestPipelinePhase4) ... ok

----------------------------------------------------------------------
Ran 25 tests in 3.807s

OK
```

