# Phase 1 Implementation Plan: Data Contracts & Multi-Hypothesis Generation

## Goal Description
Implement **Phase 1** of the Solution & Ideation Pipeline Redesign. This phase lays the foundation by establishing strongly-typed Pydantic data contracts across the entire pipeline and implementing the **Multi-Hypothesis Generator** (`src/pipeline/hypothesize.py`).

Phase 1 directly eliminates two major flaws observed in the current pipeline:
1. **Evidence Drift / Hallucination** (e.g. OpenAPI evidence turning into CSVForge).
2. **Structural Mode Collapse ("Single-Pane Web App" Blandness)** by forcing the LLM to generate 3–5 distinct structural product archetypes grounded in the user's raw manual workarounds.

---

## User Review Required

> [!NOTE]
> **Status: COMPLETED & VERIFIED**
> Phase 1 implementation and testing completed on Cluster 0 with local `ollama gpt-oss:20b`. 5/5 unit tests passed cleanly (`tests/test_pipeline_phase1.py`).

---

## Proposed Changes

```mermaid
flowchart TD
    subgraph Data["Input Data Sources"]
        C["data/clusters.json"]
        P["data/problems.jsonl"]
        V["data/validated.csv"]
    end

    subgraph Pipeline["Phase 1: src/pipeline/"]
        S["schema.py (Pydantic Contracts)"]
        H["hypothesize.py (Multi-Archetype Generator)"]
        Cache["data/cache/hypotheses/cluster_{id}.json"]
    end

    subgraph Verification["Verification Suite"]
        T["tests/test_pipeline_phase1.py"]
    end

    C & P & V --> H
    S --> H
    H --> Cache
    H --> T
```

---

### Component 1: Data Contracts & Schemas

#### [NEW] `src/pipeline/__init__.py`
Empty module initializer for the pipeline package.

#### [NEW] `src/pipeline/schema.py`
Define typed Pydantic models for the entire pipeline lifecycle:
- **`ProductArchetype` (Enum):**
  - `IN_SITU_DEVFLOW`: CLI, pre-commit hook, GitHub Action, IDE plugin (zero context-switching).
  - `HEADLESS_MIDDLEWARE`: Micro-proxy, webhook transformer, local daemon.
  - `ZERO_DATA_CLIENT_WASM`: Client-side in-memory browser utility with zero server persistence.
  - `WORKFLOW_GLUE`: Inter-ecosystem bridge syncing two tools that don't talk.
  - `OPINIONATED_LINTER_SCAFFOLD`: Framework-specific policy enforcer or code generator.
- **`EvidenceRecord`**: Source URL, raw quote, author, pain score, publication context.
- **`ProblemContext`**: Normalized cluster and problem data passed into ideation.
- **`SolutionHypothesis`**:
  - `opportunity_id`, `problem_id`, `cluster_id`
  - `solution_name`: Snappy, concrete title
  - `archetype`: One of the enforced `ProductArchetype` values
  - `target_segment`: Highly specific user segment
  - `triggering_context`: Exact moment the developer runs/needs this
  - `replaced_workaround`: The exact ugly manual script or coping mechanism replaced
  - `core_mechanism`: How the tool actually works
  - `why_incumbent_fails`: Why Postman/GitHub/VS Code won't solve this immediately
  - `key_assumptions`: Critical unknowns to be vetted downstream
  - `search_queries`: Realistic keyword signals
- **`HypothesisSet`**: Container holding 3–5 diverse hypotheses per cluster.
- **Future Stage Stubs**: `CompetitorRecord`, `HostileCritique`, `WedgeAssessment`, `MVPSpec`, `DecisionGate` so Phase 2–4 can build directly on top.

---

### Component 2: Multi-Archetype Hypothesis Generator

#### [NEW] `src/pipeline/hypothesize.py`
Implements Stage 2 of the pipeline:
1. **Input Loader:**
   Loads cluster members and parses problem evidence quotes from `data/clusters.json` and `data/problems.jsonl`.
2. **Grounding & Anti-Drift Guardrails in Prompt:**
   - Feeds verbatim developer evidence quotes.
   - Forbids drifting into unrelated problem domains.
   - Enforces generating 3 to 5 candidate solutions across **at least 3 different archetypes**.
   - Prohibits generic "single-page web apps with split-pane" unless strictly justified as a zero-data client WASM tool.
   - Demands that each hypothesis directly mutates and automates the **observed manual workaround**.
3. **Pydantic Validation & Retry:**
   Validates LLM JSON output against `HypothesisSet`. Retries on validation failure or missing archetypes.
4. **Caching:**
   Saves responses in `data/cache/hypotheses/cluster_{id}.json` to make testing deterministic and cost-effective.
5. **CLI Interface:**
   Supports running on a single cluster (e.g. `--cluster-id 0`) or bulk processing (`--top-n 5`).

---

### Component 3: Verification & Test Suite

#### [NEW] `tests/test_pipeline_phase1.py`
Automated test suite using `pytest` (or standalone runner via python):
- **Schema Validation Tests:** Ensure all Pydantic models serialize/deserialize properly with enum constraints.
- **Anti-Drift Regression Test (Cluster 0):**
  - Run hypothesis generation on Cluster 0 (OpenAPI Spec Generation & Synchronization).
  - Verify that *none* of the generated hypotheses mention CSV or irrelevant concepts.
  - Verify that all hypotheses focus on OpenAPI/API tooling.
- **Archetype Diversity Test:**
  - Verify that the generated hypotheses for Cluster 0 contain at least 3 distinct archetypes (e.g. `IN_SITU_DEVFLOW`, `WORKFLOW_GLUE`, `HEADLESS_MIDDLEWARE`).

---

## Verification Plan

### Automated Tests
```powershell
& .\.venv\Scripts\python.exe -m pytest tests/test_pipeline_phase1.py -v
```
*(Or fallback to running the test runner script directly if pytest is not installed)*:
```powershell
& .\.venv\Scripts\python.exe tests/test_pipeline_phase1.py
```

### Manual Verification
1. Run hypothesis generation on Cluster 0:
   ```powershell
   & .\.venv\Scripts\python.exe -m src.pipeline.hypothesize --cluster-id 0 --force
   ```
2. Inspect `data/cache/hypotheses/cluster_0.json` to confirm:
   - High-conviction solutions (e.g., OpenAPI-to-MCP bridge, CI breaking change linter action, mock server daemon).
   - Zero evidence drift (no CSVForge).
   - Rich, distinct structural archetypes instead of bland web forms.
