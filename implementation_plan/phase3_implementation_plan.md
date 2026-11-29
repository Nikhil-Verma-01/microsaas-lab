# Phase 3 Implementation Plan: Wedge Discovery, MVP Scoping & GTM Validation

## Goal Description

Following the completion and verification of Phase 1 (Multi-Archetype Hypotheses) and Phase 2 (Competitive Intelligence & Hostile Critic), Phase 3 implements the core product definition stages:

1. **Stage 5 — `wedge.py` (Differentiated Wedge Finder):**
   - Synthesizes problem evidence, competitor intelligence, and hostile critique.
   - Formulates and verifies the canonical wedge statement:
     > *For [specific user] who needs to [specific job] in [specific context], existing alternatives fail because [evidence-backed limitation]. This product provides [specific advantage] without requiring [important source of friction].*
   - Strictly rejects ideas relying on buzzwords ("AI-powered", "simpler", "better UX") or where existing alternatives already solve the workflow.
   - Outputs `WedgeAssessment` with verdict `credible_wedge | possible_but_unproven | no_wedge`.

2. **Stage 6 — `mvp.py` (Scope-Constrained Wedge-Testing MVP Designer):**
   - Strictly gates on wedge survival (`credible_wedge` or `possible_but_unproven`).
   - Limits scope to **1 core end-to-end workflow** to test the wedge (not a multi-tenant platform).
   - Enforces explicit non-features, concrete acceptance criteria, and pre-build validation experiment.
   - Decomposes build time across frontend, backend, integration, security/testing, deployment for a solo builder within 1–2 weeks (hard gate $\le$ 4 weeks).
   - Outputs `MVPSpec`.

3. **Stage 7-8 — `gtm.py` (Distribution & Monetization Evaluator):**
   - Assesses realistic path to the **first 100 relevant users** without generic "SEO + Reddit + Product Hunt" hand-waving.
   - Classifies user intent (`informational`, `utility`, `transactional`) and usage frequency (`daily`, `weekly`, `occasional`, etc.).
   - Specifies a concrete first distribution experiment with measurable success threshold and low/zero budget.
   - Validates monetization model economics without hallucinating traffic/CPC numbers (enforces "unknown" if unmeasured).
   - Outputs `GTMPlan` with verdict `plausible | conditional | weak | unknown`.

---

## Architecture Diagram

```mermaid
flowchart TD
    H["data/cache/hypotheses/cluster_0.json\n(SolutionHypothesis)"]
    Comp["data/cache/competitors/opp_{id}.json\n(CompetitorResearch)"]
    Crit["data/cache/critiques/opp_{id}.json\n(HostileCritique)"]

    CritGate{"Critic Verdict Gate"}
    Crit --> CritGate
    CritGate -->|"reject"| EarlyReject["REJECT (Skip Wedge/MVP)"]
    CritGate -->|"survives / conditions / needs_evidence"| Stage5

    subgraph Stage5["Stage 5: Differentiated Wedge Finder (wedge.py)"]
        H & Comp & Crit --> W_LLM["LLM Wedge Synthesis\n(Prompt E: gpt-oss:20b)"]
        W_LLM --> W_Val["Template & Anti-Buzzword Validation"]
        W_Val --> W_Cache["data/cache/wedges/opp_{id}.json\n(WedgeAssessment)"]
    end

    W_Gate{"Wedge Verdict Gate"}
    W_Cache --> W_Gate
    W_Gate -->|"no_wedge"| WedgeReject["REJECT (No Defensible Gap)"]
    W_Gate -->|"credible_wedge / possible_but_unproven"| Stage6 & Stage7

    subgraph Stage6["Stage 6: Minimal MVP Designer (mvp.py)"]
        W_Cache --> MVP_LLM["LLM MVP Scoper\n(Prompt F: gpt-oss:20b)"]
        MVP_LLM --> MVP_Val["Scope Enforcement (1 Workflow + Non-features)"]
        MVP_Val --> MVP_Cache["data/cache/mvps/opp_{id}.json\n(MVPSpec)"]
    end

    subgraph Stage7["Stage 7-8: GTM & Monetization (gtm.py)"]
        W_Cache --> GTM_LLM["LLM GTM Skeptic\n(Prompt G: gpt-oss:20b)"]
        GTM_LLM --> GTM_Val["First 100 Users & Intent Validation"]
        GTM_Val --> GTM_Cache["data/cache/gtm/opp_{id}.json\n(GTMPlan)"]
    end
```

---

## User Review Required

> [!IMPORTANT]
> **CPU Execution & Token Scoping:**
> Similar to Phase 2, `gpt-oss:20b` on Intel CPU requires lean prompts and focused schema responses (`max_tokens=800-900`, `temperature=0.2`). All stages persist output to JSON cache in `data/cache/` so subsequent steps and test suites run instantaneously without repeating inference.

---

## Detailed Implementation Steps

### Step 1: Config Directory Setup (`src/config.py`)
- Add `WEDGE_CACHE_DIR = CACHE_DIR / "wedges"`
- Add `MVP_CACHE_DIR = CACHE_DIR / "mvps"`
- Add `GTM_CACHE_DIR = CACHE_DIR / "gtm"`
- Ensure directories exist automatically on import.

### Step 2: Schema Enhancements (`src/pipeline/schema.py`)
- **`WedgeVerdict`**: Enum `credible_wedge`, `possible_but_unproven`, `no_wedge`.
- **`WedgeAssessment`**:
  - `opportunity_id: str`
  - `target_segment: str`
  - `specific_job: str`
  - `context: str`
  - `existing_alternative_failure: str`
  - `evidence_for_gap: list[str]`
  - `proposed_differentiation: str`
  - `why_not_just_a_feature_label: str`
  - `reason_incumbent_might_not_solve: str`
  - `wedge_statement: str`
  - `wedge_confidence_basis: str`
  - `critical_unknowns: list[str]`
  - `verdict: WedgeVerdict`
  - `rejection_reason: Optional[str] = None`
- **`MVPEstimate` / Breakdown**:
  - `frontend_estimate: str`
  - `backend_estimate: str`
  - `integration_estimate: str`
  - `security_and_testing_estimate: str`
  - `deployment_estimate: str`
  - `total_estimate_range: str`
  - `total_estimated_days: int`
- **`MVPSpec`**:
  - `opportunity_id: str`
  - `hypothesis_to_test: str`
  - `primary_user: str`
  - `trigger: str`
  - `core_workflow: str`
  - `inputs: list[str]`
  - `outputs: list[str]`
  - `minimum_features: list[str]`
  - `explicit_non_features: list[str]`
  - `acceptance_criteria: list[str]`
  - `success_metric: str`
  - `prebuild_validation_experiment: str`
  - `frontend_estimate: str`
  - `backend_estimate: str`
  - `integration_estimate: str`
  - `security_and_testing_estimate: str`
  - `deployment_estimate: str`
  - `maintenance_risks: list[str]`
  - `total_estimate_range: str`
  - `assumptions: list[str]`
- **`SearchIntent`**: Enum `informational`, `utility`, `transactional`, `mixed`, `unknown`.
- **`UsageFrequency`**: Enum `daily`, `weekly`, `monthly`, `occasional`, `one_time`, `unknown`.
- **`GTMVerdict`**: Enum `plausible`, `conditional`, `weak`, `unknown`.
- **`GTMPlan` / `DistributionMonetizationAssessment`**:
  - `opportunity_id: str`
  - `target_user_profile: str`
  - `top_distribution_channels: list[str]`
  - `channel_specific_reasoning: str`
  - `exact_search_or_community_intents: list[str]`
  - `first_experiment: str`
  - `experiment_cost_and_time: str`
  - `success_threshold: str`
  - `first_100_users_path: str`
  - `usage_frequency: UsageFrequency`
  - `search_intent: SearchIntent`
  - `monetization_model: str`
  - `willingness_to_pay_evidence: str`
  - `required_search_or_ad_data: str`
  - `key_economic_unknowns: list[str]`
  - `verdict: GTMVerdict`

### Step 3: Implement Stage 5 (`src/pipeline/wedge.py`)
- Function `assess_wedge(hypothesis, competitors, critique, problem_context=None, client=None, model=None, force=False) -> WedgeAssessment`
- Short-circuit: if critique is `REJECT`, automatically generate a rejected `WedgeAssessment(verdict=WedgeVerdict.NO_WEDGE, rejection_reason="Rejected by hostile critique")`.
- Prompt E formatting with anti-buzzword constraints ("AI-powered", "simpler", "better UX" prohibited as standalone reasons).
- Wedge statement template formatting and verification.
- Local JSON caching under `data/cache/wedges/{opp_id}.json`.

### Step 4: Implement Stage 6 (`src/pipeline/mvp.py`)
- Function `design_mvp(hypothesis, wedge, client=None, model=None, force=False) -> Optional[MVPSpec]`
- Gate check: if `wedge.verdict == WedgeVerdict.NO_WEDGE`, return `None` (do not waste resources designing an MVP for a rejected idea).
- Prompt F formatting enforcing solo builder feasibility, exactly 1 core workflow, explicit non-features, and category-level time estimation.
- Local JSON caching under `data/cache/mvps/{opp_id}.json`.

### Step 5: Implement Stage 7-8 (`src/pipeline/gtm.py`)
- Function `evaluate_gtm(hypothesis, wedge, client=None, model=None, force=False) -> Optional[GTMPlan]`
- Gate check: if `wedge.verdict == WedgeVerdict.NO_WEDGE`, return `None`.
- Prompt G formatting requiring actionable first experiment, realistic first 100 users path, and prohibition of fabricated search numbers.
- Local JSON caching under `data/cache/gtm/{opp_id}.json`.

### Step 6: Unit and Integration Testing (`tests/test_pipeline_phase3.py`)
- Test wedge formulation, validation, and template adherence.
- Test hostile critic kill gate (critic `REJECT` immediately kills wedge).
- Test wedge rejection gate (wedge `no_wedge` skips MVP and GTM).
- Test MVP constraint validation (explicit non-features present, estimates formatted).
- Test GTM plan intent categorization and unknown metrics guardrails.
- Ensure all tests (Phase 1, Phase 2, Phase 3) pass with 100% success.
