# Solution & Ideation Pipeline Redesign — Implementation Plan

## 1. Executive Summary & Root Cause Analysis

### 1.1 Context
MicroSaaS Lab currently succeeds in extracting grounded, high-signal developer problems from GitHub issues and Hacker News discussions. However, the downstream **solution synthesis and ideation pipeline** consistently produces generic, conventional, and unviable product proposals ("bland thinking").

### 1.2 Identified Failure Modes
1. **Structural Mode Collapse ("Single-Pane Web App" Bias):**
   Across disparate problem domains (CSV parsing, OpenAPI synchronization, niche language testing, JSON tokens), the current generator invariably outputs:
   > *"A single-page web app with split-pane / drag-and-drop file upload, instant validation, downloadable Go CLI, monetized via Google AdSense and a $5–$10/mo Pro tier."*
2. **Evidence Drift & Hallucination:**
   In single-turn generation, prompt examples override actual evidence. For instance, Cluster 0 (OpenAPI Spec Sync & Mocking) produced **CSVForge** (a CSV validator) because CSV examples were present in the system prompt.
3. **1-to-1 Problem-to-Opportunity Coupling:**
   The pipeline forces every problem cluster into exactly one immediate solution candidate, skipping the divergent hypothesis generation step.
4. **Self-Justification Without Adversarial Pressure:**
   A single LLM prompt creates the proposal, claims a market gap, self-assigns high confidence (75–85%), and estimates high AdSense/SaaS scores without external verification or hostile criticism.
5. **Absence of a Differentiated Wedge:**
   Solutions attempt to be broad tools ("CSV validator", "OpenAPI diff tool") rather than sharp wedges solving a specific, unserved edge case where incumbents fail.

---

## 2. Target Architecture

The redesigned pipeline separates **Problems** from **Opportunities** and introduces multi-stage falsification:

```mermaid
flowchart TD
    subgraph Engine1["1. Discovery Engine"]
        A[Raw Sources: GitHub / HN] --> B[Extracted Problem Records]
        B --> C[Problem Validation & Gate]
    end

    subgraph Engine2["2. Opportunity Engine (Anti-Bland Ideation)"]
        C -->|Validated Problem| D[Generate 3–5 Distinct Solution Archetypes]
        D --> E[Multi-Source Competitive & Workaround Research]
        E --> F[Hostile Solution Critique]
        F -->|Adversarial Review| G[Differentiated Wedge Analysis]
        G -->|No Defensible Wedge| R1[REJECT / HOLD]
    end

    subgraph Engine3["3. MVP & Go-to-Market Engine"]
        G -->|Credible Wedge| H[Smallest Wedge-Testing MVP Spec]
        H --> I[Targeted First-100-Users Acquisition Experiment]
        H --> J[Grounded Monetization Assessment]
        H --> K[Build & Maintenance Breakdown]
    end

    subgraph Engine4["4. Audit & Scoring Engine"]
        I & J & K --> L[Evidence & Consistency Audit]
        L --> M[Deterministic Scoring & Kill Gates]
        M --> N[Final Status: RANK / HOLD / REJECT]
    end
```

---

## 3. Data Models & Schemas

The new pipeline operates on strongly-typed schemas defined in `src/pipeline/schema.py`:

### 3.1 Problem Record
```json
{
  "problem_id": "prob_openapi_001",
  "title": "OpenAPI Specification Drift in Fast-Paced CI Pipelines",
  "target_users": ["backend developers", "API platform engineers"],
  "user_job": "Verify backward compatibility and auto-generate client SDKs on pull requests",
  "pain_points": [
    "False positives in CI diffs due to path versioning noise (/v1 vs /v2)",
    "Manual maintenance of hand-written MCP tool definitions"
  ],
  "observed_workarounds": [
    "Custom bash scripts with jq and regex",
    "Manual copy-pasting of curl commands"
  ],
  "evidence_ids": ["github_435433693", "hn_37984054"],
  "validation_status": "validated"
}
```

### 3.2 Solution Hypothesis (1-to-Many per Problem)
```json
{
  "opportunity_id": "opp_openapi_001_a",
  "problem_id": "prob_openapi_001",
  "solution_name": "MCP-SpecSync Action",
  "archetype": "in_situ_ci_action",
  "target_segment": "Teams building LLM agent tooling with OpenAPI backends",
  "triggering_context": "On git push / PR creation in GitHub Actions",
  "replaced_workaround": "Hand-authoring Model Context Protocol (MCP) tool schemas",
  "core_mechanism": "Automated zero-config compilation of OpenAPI 3.1 endpoints into typed MCP servers",
  "assumptions": ["Developers use OpenAPI 3.x and standard operationIds"],
  "status": "candidate"
}
```

### 3.3 Competitive & Workaround Record
```json
{
  "opportunity_id": "opp_openapi_001_a",
  "alternatives": [
    {
      "name": "Spectral",
      "type": "open_source_linter",
      "coverage": "Lints OpenAPI rules but does not generate MCP tool bridges",
      "pricing": "free_oss",
      "source_url": "https://github.com/stoplightio/spectral"
    }
  ],
  "incumbent_blindspot": "Postman/Swagger focus on cloud API hubs, not local LLM agent tool protocol generation."
}
```

### 3.4 Hostile Critique Record
```json
{
  "opportunity_id": "opp_openapi_001_a",
  "objections": [
    "Is MCP adoption broad enough to support commercial SaaS?",
    "Could Anthropic or OpenAI release an official OpenAPI-to-MCP converter?"
  ],
  "workflow_friction_risk": "low",
  "incumbent_absorption_risk": "medium",
  "verdict": "survives_with_conditions",
  "condition": "Must target solo builders and agent teams who need local zero-config generation immediately."
}
```

### 3.5 Differentiated Wedge Assessment
```json
{
  "opportunity_id": "opp_openapi_001_a",
  "wedge_statement": "For backend teams building LLM agents who need to expose existing REST APIs to Claude/Cursor, existing API generators fail because they produce static client SDKs rather than live MCP servers. This product provides automated OpenAPI-to-MCP generation as a zero-dependency CLI/GitHub Action.",
  "is_defensible": true,
  "verdict": "credible_wedge"
}
```

---

## 4. Prompt Engineering & Anti-Bland Guardrails

### 4.1 Forcing Divergent Product Archetypes
The solution hypothesis generator (`Prompt B`) explicitly prohibits defaulting to a generic web app. It requires candidates to span across distinct structural archetypes:

1. **In-Situ Developer Flow:** CLI, pre-commit hook, GitHub Action, IDE/LSP plugin (zero tab switching).
2. **Headless / Middleware:** Micro-proxy, webhook gateway, background sync daemon.
3. **Zero-Data Client-Side WASM Utility:** Local in-browser execution with zero telemetry/server persistence (for air-gapped or sensitive data).
4. **Workflow Glue / Adapter:** Bi-directional bridge between disjoint ecosystems (e.g. OpenAPI ↔ MCP, Kaggle ↔ Local DevContainer).
5. **Opinionated Policy Linter / Scaffold:** Framework-specific rule validator and code generator.

### 4.2 Grounding in the Observed Workaround
Hypothesis generation must directly take the **observed manual workaround** (e.g., bash scripts, manual regex, spreadsheet manipulation) as the seed input. The product must automate the specific friction point of that exact workaround rather than solving an abstract category.

### 4.3 Hostile Critic (Prompt D) Mandate
The critic prompt operates under an adversarial persona instructed to find reasons for failure:
- Commodity risk (Can an LLM write this in 1 prompt?).
- Incumbent risk (Can GitHub/Postman add this as a minor toggle?).
- Frequency risk (Is this used once a year or daily in CI?).
- Willingness-to-pay risk (Will developers actually pay or just use free OSS?).

---

## 5. Codebase Structure & Modular Refactoring

The monolithic `src/ideate.py` script is replaced by a modular pipeline under `src/pipeline/`:

```text
src/
├── pipeline/
│   ├── __init__.py
│   ├── schema.py              # Pydantic / Typed data structures
│   ├── hypothesize.py         # Stage 2: Multi-archetype solution generator (COMPLETED)
│   ├── competitors.py         # Stage 3: Zero-cost DuckDuckGo (ddgs) web search & competitor extractor
│   ├── critique.py            # Stage 4: Adversarial hostile critic
│   ├── wedge.py               # Stage 5: Wedge finder and validator
│   ├── mvp.py                 # Stage 6: Scope-constrained MVP designer
│   ├── gtm.py                 # Stage 7-8: Acquisition & monetization evaluator
│   ├── audit.py               # Stage 9: Evidence & consistency auditor
│   ├── decision.py            # Stage 10: Deterministic scoring & kill gates
│   └── orchestrator.py        # End-to-end runner with caching & state machine
├── config.py                  # API keys, model routing, paths
└── ...
```

---

## 6. Deterministic Scoring & Kill Gates

Scores are computed programmatically in `decision.py` from verified variables, not self-assigned by an LLM prompt:

$$\text{Opportunity Score} = P_{\text{strength}} \times E_{\text{conf}} \times W_{\text{strength}} \times D_{\text{pot}} \times M_{\text{pot}} \times B_{\text{ease}} \times (1 - C_{\text{comp}}) \times (1 - C_{\text{commod}})$$

### Hard Kill Gates (Deterministic):
- **Gate 1 (No Wedge):** If `wedge_verdict == "no_wedge"`, candidate status $\rightarrow$ `REJECTED`.
- **Gate 2 (Critic Veto):** If hostile critic verdict $\rightarrow$ `REJECT`, candidate status $\rightarrow$ `REJECTED`.
- **Gate 3 (Evidence Mismatch):** If evidence audit finds unsupported or contradictory core claims $\rightarrow$ `HOLD_FOR_EVIDENCE`.
- **Gate 4 (MVP Oversize):** If minimum build estimate $> 4 \text{ weeks}$ for a solo developer $\rightarrow$ `HOLD / SCOPE_REDUCE`.

---

## 7. Phased Implementation Roadmap

```mermaid
flowchart LR
    P1[Phase 1: Schemas & Multi-Hypothesis Generator] --> P2[Phase 2: Competitor Research & Hostile Critic]
    P2 --> P3[Phase 3: Wedge Validator & MVP Designer]
    P3 --> P4[Phase 4: Deterministic Scoring & CLI Orchestration]
```

### Phase 1: Data Contracts & Multi-Hypothesis Generation [COMPLETED]
- [x] Create `src/pipeline/schema.py` with full Pydantic data models.
- [x] Implement `src/pipeline/hypothesize.py` enforcing 3–5 distinct structural archetypes per problem cluster.
- [x] Integrate with local `ollama gpt-oss:20b` (configured in `.env` and `src/config.py`).
- [x] Add regression tests (`tests/test_pipeline_phase1.py`) verifying anti-drift on Cluster 0 (5/5 tests passing).

### Phase 2: Competitive Intelligence & Hostile Critique [COMPLETED]
- [x] Implement `src/pipeline/competitors.py` using **DuckDuckGo Search (`ddgs`)** (100% free, zero API key required, already verified) to query OSS, native tools, and existing utilities.
- [x] Implement `src/pipeline/critique.py` running adversarial reviews with `gpt-oss:20b` to filter out weak, commodity ideas.
- [x] Add Phase 2 tests (`tests/test_pipeline_phase2.py`) verifying competitor extraction and critique gating (6/6 tests passing).

### Phase 3: Wedge Synthesis, MVP Scoping & GTM Validation [COMPLETED]
- [x] Implement `src/pipeline/wedge.py` to enforce the Wedge Formula and reject non-differentiated ideas.
- [x] Implement `src/pipeline/mvp.py` and `src/pipeline/gtm.py` for concrete, task-level solo-builder MVP definitions and acquisition tests.
- [x] Add Phase 3 tests (`tests/test_pipeline_phase3.py`) verifying wedge formulation, MVP bounds, and GTM gates (7/7 tests passing; 18/18 total).

### Phase 4: Scoring Engine & End-to-End Orchestrator [COMPLETED]
- [x] Implement `src/pipeline/decision.py` calculating objective scores and enforcing kill gates.
- [x] Implement `src/pipeline/orchestrator.py` with stage caching, JSON persistence, and markdown report generation.
- [x] Add Phase 4 tests (`tests/test_pipeline_phase4.py`) verifying scoring, kill gates, and report generation (7/7 tests passing; 25/25 total).
- [x] Re-run the pipeline on Cluster 0 and verify generated `data/pipeline_report.md` and `data/pipeline_scores.csv`.

