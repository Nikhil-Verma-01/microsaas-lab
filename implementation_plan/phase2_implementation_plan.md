# Phase 2 Implementation Plan: Competitive Intelligence & Hostile Critic

## Goal Description

Phase 1 produced diverse, non-bland solution hypotheses grounded in real evidence. Phase 2 now **stress-tests** each hypothesis by:

1. **Stage 3 — `competitors.py`:** Zero-cost multi-source web search using **DuckDuckGo (`ddgs`)** (100% free, no API key required, already installed in `.venv`) to discover real existing alternatives (OSS projects on GitHub, native platform capabilities, commercial products, free utilities).
2. **Stage 4 — `critique.py`:** An adversarial LLM call (Prompt D from the spec) that attacks each hypothesis using the competitor research as evidence. The critic's sole job is to identify fatal flaws.

Together these two stages act as a **kill filter**: each hypothesis exits Phase 2 with one of `survives | survives_with_conditions | needs_evidence | reject`. Only survivors advance to Phase 3 (Wedge & MVP).

---

## Architecture Diagram

```mermaid
flowchart TD
    H["data/cache/hypotheses/cluster_0.json\n(4 SolutionHypothesis objects from Phase 1)"]

    subgraph Stage3["Stage 3: Competitive Research (Zero-Cost)"]
        S3_Q["Build search queries\n(Tool, OSS library, and native alternatives)"]
        S3_S["DuckDuckGo Search Engine (ddgs)\n[100% FREE, Zero API Key Needed]"]
        S3_L["LLM Structure Pass\n(extract CompetitorRecord list from web snippets)"]
        S3_C["data/cache/competitors/opp_{id}.json"]
        S3_Q --> S3_S --> S3_L --> S3_C
    end

    subgraph Stage4["Stage 4: Hostile Critique"]
        S4_P["Build critic prompt:\nhypothesis + competitor records"]
        S4_L["LLM Critic Call\ngpt-oss:20b @ Ollama"]
        S4_C["data/cache/critiques/opp_{id}.json"]
        S4_P --> S4_L --> S4_C
    end

    H --> Stage3 --> Stage4

    S4_C --> D{{"Verdict filter"}}
    D -->|"reject"| R["REJECTED – no further processing"]
    D -->|"needs_evidence"| NE["HOLD – flagged for human review"]
    D -->|"survives / survives_with_conditions"| OK["→ Phase 3: Wedge & MVP"]
```

---

## Search Engine Strategy: 100% Free via DuckDuckGo

> [!NOTE]
> **Zero-Cost Web Search (No Brave API Key Needed):**
> Instead of requiring a paid or subscription-limited API, `src/pipeline/competitors.py` uses **`ddgs` (DuckDuckGo)** which is already installed and verified in `.venv`.
> - **Cost:** $0.00
> - **API Key:** None needed
> - **Output:** Direct URLs, titles, and grounded page snippets from GitHub, documentation sites, and commercial product pages.
> - **Brave Support:** Optional fallback if `BRAVE_API_KEY` is ever added in `.env`.

> [!TIP]
> **CPU Inference Optimization:**
> For local `gpt-oss:20b` on CPU, competitor extraction uses concise prompt schemas, and the hostile critic prompt is scoped to `max_tokens=800` with the configured `LLM_TIMEOUT = 900.0s`.

---

## Proposed Changes

```mermaid
flowchart LR
    A["src/config.py\n[MODIFY]"] --> B
    B["src/pipeline/schema.py\n[MODIFY]"] --> C
    C["src/pipeline/competitors.py\n[NEW]"] --> D
    D["src/pipeline/critique.py\n[NEW]"] --> E
    E["tests/test_pipeline_phase2.py\n[NEW]"]
```

---

### Component 1: Config

#### [MODIFY] `src/config.py`
Add cache path constants for competitor intelligence and hostile critiques:

```python
COMPETITOR_CACHE_DIR = CACHE_DIR / "competitors"
COMPETITOR_CACHE_DIR.mkdir(parents=True, exist_ok=True)
CRITIQUE_CACHE_DIR = CACHE_DIR / "critiques"
CRITIQUE_CACHE_DIR.mkdir(parents=True, exist_ok=True)
```

---

### Component 2: Schema Expansion

#### [MODIFY] `src/pipeline/schema.py`
Flesh out the `CompetitorRecord`, `CompetitorResearch`, and `HostileCritique` models:

**`CompetitorRecord` & `CompetitorResearch`:**
```python
class AlternativeType(str, Enum):
    DIRECT_COMMERCIAL = "direct_commercial"
    OPEN_SOURCE = "open_source"
    FREE_UTILITY = "free_utility"
    NATIVE_PLATFORM = "native_platform"
    GENERAL_PURPOSE = "general_purpose"
    MANUAL_WORKAROUND = "manual_workaround"

class CompetitorRecord(BaseModel):
    opportunity_id: str
    name: str
    url: str = ""
    alternative_type: AlternativeType
    target_user: str = ""
    supported_workflow: str = ""
    feature_overlap: str = "medium"    # low | medium | high | unknown
    pricing_status: str = "unknown"     # free | paid | open_source | bundled | unknown
    strengths: list[str] = Field(default_factory=list)
    limitations: list[str] = Field(default_factory=list)
    confidence_basis: str = "verified_search"  # verified_search | llm_memory | unknown

class CompetitorResearch(BaseModel):
    opportunity_id: str
    cluster_id: int
    alternatives: list[CompetitorRecord] = Field(default_factory=list)
    search_queries_used: list[str] = Field(default_factory=list)
    likely_saturation: str = "unknown"  # low | medium | high | unknown
    strongest_existing_substitute: str = ""
    what_remains_unverified: list[str] = Field(default_factory=list)
    search_provider: str = "duckduckgo" # "duckduckgo" | "brave" | "llm_only"
```

**`HostileCritique`:**
```python
class CritiqueVerdict(str, Enum):
    SURVIVES = "survives"
    SURVIVES_WITH_CONDITIONS = "survives_with_conditions"
    NEEDS_EVIDENCE = "needs_evidence"
    REJECT = "reject"

class HostileCritique(BaseModel):
    opportunity_id: str
    strongest_reasons_to_reject: list[str] = Field(default_factory=list)
    unsupported_assumptions: list[str] = Field(default_factory=list)
    evidence_that_contradicts: list[str] = Field(default_factory=list)
    likely_failure_modes: list[str] = Field(default_factory=list)
    cheapest_test_to_disprove: str = ""
    additional_research_needed: list[str] = Field(default_factory=list)
    incumbent_absorption_risk: str = "medium"   # low | medium | high
    commoditization_risk: str = "medium"         # low | medium | high
    workflow_friction_risk: str = "medium"       # low | medium | high
    verdict: CritiqueVerdict = CritiqueVerdict.NEEDS_EVIDENCE
```

---

### Component 3: Competitor Research (Zero-Cost Web Search)

#### [NEW] `src/pipeline/competitors.py`
**Stage 3: Competitive Intelligence Researcher.**

1. **Query Construction:**
   For each hypothesis, generates 3 targeted query variants:
   - `{solution_name} alternative tool` (direct commercial tools)
   - `{replaced_workaround} open source github` (OSS libraries/repos)
   - `{search_query[0]}` (grounded user intent query)
2. **Search Engine Execution:**
   - Calls `ddgs.DDGS().text(query, max_results=4)` for zero-cost web results.
   - Falls back to Brave if `BRAVE_API_KEY` is present.
   - Extracts title, URL (`href`), and summary body.
3. **Structured Entity Extraction (Prompt C):**
   - Feeds the web snippets into `gpt-oss:20b` to extract structured `CompetitorRecord` objects with grounded URLs.
4. **Caching:**
   - Saved in `data/cache/competitors/opp_{id}.json`.

---

### Component 4: Hostile Critic

#### [NEW] `src/pipeline/critique.py`
**Stage 4: Adversarial Solution Critic.**

1. **Adversarial Persona (Prompt D):**
   - Given the hypothesis and the grounded competitor alternatives, the model is strictly commanded to attack the concept.
2. **Evaluation Dimensions:**
   - Does an open-source tool (e.g. Stoplight Prism) already solve this?
   - Can an incumbent (e.g. Postman, GitHub, VS Code) absorb this as a minor update?
   - Is workflow switching friction too high?
   - Is willingness-to-pay absent?
   - Can a general LLM prompt commoditize the entire feature?
3. **Verdict Assignment:**
   - Returns one of `survives`, `survives_with_conditions`, `needs_evidence`, or `reject`.
4. **Caching:**
   - Saved in `data/cache/critiques/opp_{id}.json`.

---

### Component 5: Tests & Verification

#### [NEW] `tests/test_pipeline_phase2.py`
- **Search Engine Unit Test:** Verify DuckDuckGo (`ddgs`) searches return structured web results with valid URLs without requiring an API key.
- **Competitor Schema Validation:** Verify `CompetitorResearch` serialization and constraints.
- **Critic Schema Validation:** Verify `HostileCritique` serialization and `CritiqueVerdict` enums.
- **End-to-End Cluster 0 Test:** Execute competitor research and hostile critique on `opp_0_h1` (or cached output) and verify grounded substitute identification.

---

## Verification Plan

### Automated Tests
```powershell
& .\.venv\Scripts\python.exe -m unittest tests/test_pipeline_phase2.py -v
```

### Manual Verification
1. Run competitor research on Cluster 0:
   ```powershell
   & .\.venv\Scripts\python.exe -m src.pipeline.competitors --cluster-id 0 --force
   ```
   Inspect `data/cache/competitors/` to confirm:
   - Real tools discovered (e.g., Stoplight Prism, MockServer, Swagger-jsdoc).
   - Real URLs attached to competitor records.
2. Run hostile critique on Cluster 0:
   ```powershell
   & .\.venv\Scripts\python.exe -m src.pipeline.critique --cluster-id 0
   ```
   Inspect `data/cache/critiques/` to confirm:
   - Evaluated verdicts (`survives_with_conditions`, `reject`, `needs_evidence`).
   - Concrete `cheapest_test_to_disprove` generated.
