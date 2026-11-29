# MicroSaaS Lab — Full Implementation Plan (All Decisions Locked)

## Goal

Build and run the complete **evidence → problem → cluster → score → solution** intelligence pipeline across **three developer-tool niches** in one week. Every stage is wired, all decisions are final.

---

## Locked Decisions

| Decision | Value |
|---|---|
| **Niches** | Data file tooling · API/OpenAPI tooling · DevOps config tooling |
| **LLM** | OpenAI `gpt-4o-mini` (budget model, OpenAI SDK v3.26) |
| **Pass/fail threshold** | ≥ 8 of top 20 pass the 6 owner tests |
| **Existing-tool search** | Brave Search API (free tier) |
| **Embeddings** | Local `BAAI/bge-small-en-v1.5` via sentence-transformers |
| **Clustering** | HDBSCAN |

---

## User Review Required

> [!IMPORTANT]
> **`.env` file is missing.** Before any stage runs, create it from `.env.example` and fill in:
> ```
> GITHUB_TOKEN=<your token>
> USER_AGENT=microsaas-lab/0.1 (research; contact: you@example.com)
> OPENAI_API_KEY=<your key>
> BRAVE_API_KEY=<your Brave Search free-tier key>
> ```
> Get a free Brave Search API key at: https://brave.com/search/api/

> [!NOTE]
> **OpenAI SDK version note:** The venv has `openai==3.26.0`, which is the modern v3.x SDK. It uses `from openai import OpenAI` and supports structured outputs via Pydantic. No upgrade needed.

---

## Keywords (per niche)

Three separate collection runs, all output into one `data/raw.jsonl` (dedup by id):

### Niche 1 — Data File Tooling
```
csv diff json excel parquet reconcile "schema inference" "data validation"
```
Pain phrases match: "wish there was", "is there a tool", "manually", "takes hours", "workaround", "every week"

### Niche 2 — API / OpenAPI Tooling
```
openapi swagger "api spec" "breaking change" "mock server" "api docs" postman
```

### Niche 3 — DevOps Config Tooling
```
yaml kubernetes terraform "github actions" helm "ci config" "kube config"
```

---

## Pipeline Overview

```mermaid
flowchart TD
    A["Stage 0\nEnv + .env setup"] --> B["Stage 1\nCollection\n500-1k docs / niche\ndata/raw.jsonl"]
    B --> C["Stage 2\nsrc/extract.py\nLLM problem extraction\ndata/problems.jsonl"]
    C --> D["Stage 3\nsrc/cluster.py\nEmbeddings + HDBSCAN\ndata/clusters.json"]
    D --> E["Stage 4\nsrc/score.py\nWeighted scoring\ndata/scored.csv"]
    E --> F["Stage 5\nsrc/validate.py\nBrave Search\nexisting-tool check"]
    F --> G["Stage 6\nsrc/ideate.py\nSolution generation\ndata/report.md + CSV"]
    G --> H["Manual review\n6 owner tests\nGo / No-go"]
```

**Expected funnel:** ~1,500–3,000 total docs → ~600 extracted problems → ~100 clusters → ~30 validated → **Top 20 opportunities**

---

## Proposed Changes

### Stage 0 — Prerequisites

#### [MODIFY] `.env.example`

Add new keys:
```diff
 GITHUB_TOKEN=ghp_...
 USER_AGENT=microsaas-lab/0.1 (research experiment; contact: you@example.com)
-# Later stages
-ANTHROPIC_API_KEY=
+OPENAI_API_KEY=
+BRAVE_API_KEY=
+# Optional overrides
+EXTRACT_MODEL=gpt-4o-mini
+IDEATE_MODEL=gpt-4o-mini
```

#### [MODIFY] `src/config.py`

```python
from __future__ import annotations
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)
load_dotenv(ROOT / ".env")

# --- Paths ---
RAW_PATH        = DATA_DIR / "raw.jsonl"
PROBLEMS_PATH   = DATA_DIR / "problems.jsonl"
CLUSTERS_PATH   = DATA_DIR / "clusters.json"
SCORED_PATH     = DATA_DIR / "scored.csv"
REPORT_MD_PATH  = DATA_DIR / "report.md"
REPORT_CSV_PATH = DATA_DIR / "report.csv"

CACHE_DIR           = DATA_DIR / "cache"
EXTRACT_CACHE_DIR   = CACHE_DIR / "extract"
IDEATE_CACHE_DIR    = CACHE_DIR / "ideate"

# --- Env vars ---
GITHUB_TOKEN    = os.getenv("GITHUB_TOKEN", "").strip()
USER_AGENT      = os.getenv("USER_AGENT", "microsaas-lab/0.1 (research experiment)")
OPENAI_API_KEY  = os.getenv("OPENAI_API_KEY", "")
BRAVE_API_KEY   = os.getenv("BRAVE_API_KEY", "")
EXTRACT_MODEL   = os.getenv("EXTRACT_MODEL", "gpt-4o-mini")
IDEATE_MODEL    = os.getenv("IDEATE_MODEL", "gpt-4o-mini")

# --- Text hygiene ---
MAX_TEXT_CHARS = 4000
MIN_TEXT_CHARS = 60

# --- Pain phrases (ordered by signal quality) ---
PAIN_PHRASES = [
    "wish there was",
    "is there a tool",
    "no tool",
    "looking for a tool",
    "there has to be",
    "manually",
    "workaround",
    "takes hours",
    "tired of",
    "every week",
    "is there a way to",
    "how do you handle",
]

# --- Niche keyword groups ---
NICHE_KEYWORDS = {
    "data_file": ["csv", "json", "excel", "parquet", "reconcile", "schema inference", "data validation"],
    "api_openapi": ["openapi", "swagger", "api spec", "breaking change", "mock server", "api docs", "postman"],
    "devops_config": ["yaml", "kubernetes", "terraform", "github actions", "helm", "ci config", "kube config"],
}
```

#### [NEW] `PASS_FAIL.md` (create before looking at results)

```markdown
# Pass/Fail Rule
At least **8 of the top 20** opportunities must pass all 6 owner tests.
Recorded: <fill in date before running ideate.py>

## The 6 Owner Tests
1. Would I actually build this?
2. Is the problem real?
3. Is there evidence that people repeatedly experience it?
4. Can I build an MVP in 1–2 weeks?
5. Can I realistically acquire traffic?
6. Is there a monetization path?
```

---

### Stage 1 — Collection

**No new code** — existing collectors are complete. Run three collection rounds, one per niche:

```bash
# Niche 1 — Data file tooling
.venv\Scripts\python -m src.collect \
  --keywords csv json excel parquet reconcile "schema inference" "data validation" \
  --sources github hn --per-query 100 --max-phrases 8 --limit-per-source 500 \
  --gh-extra "label:enhancement" --gh-sort reactions

# Niche 2 — API / OpenAPI tooling
.venv\Scripts\python -m src.collect \
  --keywords openapi swagger "api spec" "breaking change" "mock server" "api docs" postman \
  --sources github hn --per-query 100 --max-phrases 8 --limit-per-source 500 \
  --gh-extra "label:enhancement" --gh-sort reactions

# Niche 3 — DevOps config tooling
.venv\Scripts\python -m src.collect \
  --keywords yaml kubernetes terraform "github actions" helm "ci config" \
  --sources github hn --per-query 100 --max-phrases 8 --limit-per-source 500 \
  --gh-extra "label:enhancement" --gh-sort reactions

# Inspect combined results
.venv\Scripts\python -m src.inspect_raw --n 25
```

> [!NOTE]
> **Pilot first:** Run each niche with `--limit-per-source 25 --max-phrases 4` and inspect before scaling. Keywords `kubernetes` and `terraform` can pull infra bug reports; inspect for off-topic noise.

---

### Stage 2 — Problem Extraction

#### [NEW] `src/extract.py`

Full skeleton:

```python
"""LLM problem extraction (Stage 2).

  python -m src.extract [--limit 50] [--rerun]

Reads:  data/raw.jsonl
Writes: data/problems.jsonl
Cache:  data/cache/extract/<doc_id>.json  (never re-pays for same doc)
"""
from __future__ import annotations

import argparse, json, logging
from pathlib import Path
from typing import Literal

from openai import OpenAI
from pydantic import BaseModel, ValidationError
from tqdm import tqdm

from .config import (
    EXTRACT_CACHE_DIR, EXTRACT_MODEL, OPENAI_API_KEY,
    PROBLEMS_PATH, RAW_PATH,
)

log = logging.getLogger(__name__)
client = OpenAI(api_key=OPENAI_API_KEY)

# ── Schema ────────────────────────────────────────────────────────────────────

class ExtractedProblem(BaseModel):
    doc_id: str
    is_real_problem: bool        # False = bug report / support question / spam
    tool_shaped: bool            # False = feature request for an existing product only
    problem: str                 # One concrete sentence
    user_type: str               # e.g. "backend developers using Kubernetes"
    frequency: Literal["recurring", "one_off", "unknown"]
    current_workaround: str
    pain_level: int              # 1–5
    existing_tools_mentioned: list[str]
    potential_automation: str
    likely_search_query: str     # what someone types into Google for this
    evidence_quote: str          # ≤25 words, verbatim from the source text
    confidence: float            # 0.0–1.0

# ── Prompt ────────────────────────────────────────────────────────────────────

SYSTEM_PROMPT = """\
You are a micro-SaaS opportunity researcher. Extract ONE concrete, recurring developer pain
from the provided document. Focus on problems where a small standalone free web tool could
solve it (a diff tool, validator, converter, generator, checker, etc.).

Rules:
- is_real_problem=false if it is a bug report, support question, spam, or a vague complaint.
- tool_shaped=false if it is a feature request FOR an existing product only, with no standalone value.
- Reject anything that requires network effects, large datasets, or enterprise sales to work.
- evidence_quote must be a direct verbatim snippet (≤25 words) from the document.
- pain_level: 1=minor inconvenience, 3=significant friction, 5=blocks real work.
- likely_search_query: what a developer would actually type into Google to solve this.
"""

# ── Core ──────────────────────────────────────────────────────────────────────

def _cache_path(doc_id: str) -> Path:
    safe = doc_id.replace(":", "_").replace("/", "_")
    return EXTRACT_CACHE_DIR / f"{safe}.json"

def _load_cache(doc_id: str) -> ExtractedProblem | None:
    p = _cache_path(doc_id)
    if p.exists():
        try:
            return ExtractedProblem.model_validate_json(p.read_text(encoding="utf-8"))
        except (ValidationError, Exception):
            pass
    return None

def _save_cache(prob: ExtractedProblem) -> None:
    p = _cache_path(prob.doc_id)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(prob.model_dump_json(indent=2), encoding="utf-8")

def extract_one(doc: dict, max_retries: int = 3) -> ExtractedProblem | None:
    doc_id = doc["id"]
    cached = _load_cache(doc_id)
    if cached:
        return cached

    user_content = f"Source: {doc.get('url','')}\n\n{doc.get('text','')[:3800]}"

    for attempt in range(max_retries):
        try:
            response = client.chat.completions.create(
                model=EXTRACT_MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_content},
                ],
                response_format={"type": "json_object"},
                temperature=0.1,
            )
            raw = response.choices[0].message.content or "{}"
            data = json.loads(raw)
            data["doc_id"] = doc_id
            prob = ExtractedProblem.model_validate(data)
            _save_cache(prob)
            return prob
        except (json.JSONDecodeError, ValidationError) as exc:
            log.warning("parse error doc=%s attempt=%d: %s", doc_id, attempt, exc)
        except Exception as exc:
            log.error("API error doc=%s: %s", doc_id, exc)
            break
    return None

def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--limit", type=int, default=0, help="process only N docs (0=all)")
    ap.add_argument("--rerun", action="store_true", help="ignore cache and re-extract all")
    args = ap.parse_args()

    docs = [json.loads(l) for l in RAW_PATH.read_text(encoding="utf-8").splitlines() if l.strip()]
    if args.limit:
        docs = docs[:args.limit]
    if args.rerun:
        import shutil
        shutil.rmtree(EXTRACT_CACHE_DIR, ignore_errors=True)

    stats = {"total": len(docs), "extracted": 0, "filtered": 0, "errors": 0}
    PROBLEMS_PATH.parent.mkdir(parents=True, exist_ok=True)

    with PROBLEMS_PATH.open("w", encoding="utf-8") as out:
        for doc in tqdm(docs, desc="extract"):
            prob = extract_one(doc)
            if prob is None:
                stats["errors"] += 1
                continue
            if not (prob.is_real_problem and prob.tool_shaped):
                stats["filtered"] += 1
                continue
            out.write(prob.model_dump_json() + "\n")
            stats["extracted"] += 1

    print("\nExtraction summary:")
    for k, v in stats.items():
        print(f"  {k}: {v}")
    print(f"  filter rate: {stats['filtered']/max(stats['total'],1):.0%}")
    print(f"Output: {PROBLEMS_PATH}")

if __name__ == "__main__":
    main()
```

**Cost estimate:** `gpt-4o-mini` at $0.15/M input + $0.60/M output tokens.
- 1,500 docs × 4,000 chars ≈ 1.5M tokens input ≈ **~$0.23**
- Plus output (~100 tokens/doc) ≈ **~$0.09**
- **Total Stage 2 cost: ~$0.32**

> [!TIP]
> Run with `--limit 50` first, inspect `problems.jsonl` by hand, then run full batch. If filter rate >85%, the extraction prompt needs tuning (keywords too broad).

---

### Stage 3 — Clustering

#### [NEW] `src/cluster.py`

```python
"""Embed problems + cluster with HDBSCAN (Stage 3).

  python -m src.cluster [--min-cluster-size 3] [--model BAAI/bge-small-en-v1.5]

Reads:  data/problems.jsonl
Writes: data/clusters.json
"""
from __future__ import annotations

import argparse, json, logging
import numpy as np
from pathlib import Path

from sentence_transformers import SentenceTransformer
import hdbscan
from openai import OpenAI

from .config import CLUSTERS_PATH, IDEATE_MODEL, OPENAI_API_KEY, PROBLEMS_PATH

log = logging.getLogger(__name__)

CLUSTER_REVIEW_SAMPLES = 3  # sample problems to print per cluster for manual review

def name_cluster(problems: list[str], client: OpenAI, model: str) -> str:
    sample = "\n".join(f"- {p}" for p in problems[:8])
    resp = client.chat.completions.create(
        model=model,
        messages=[{
            "role": "user",
            "content": (
                f"These developer problems all share a common theme:\n{sample}\n\n"
                "Give a short 4-8 word name for this problem cluster. "
                "Be specific and concrete. Reply with ONLY the name."
            ),
        }],
        temperature=0.2,
        max_tokens=20,
    )
    return (resp.choices[0].message.content or "unnamed").strip()

def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--min-cluster-size", type=int, default=3)
    ap.add_argument("--model", default="BAAI/bge-small-en-v1.5")
    args = ap.parse_args()

    probs = [json.loads(l) for l in PROBLEMS_PATH.read_text(encoding="utf-8").splitlines() if l.strip()]
    log.info("Loaded %d problems", len(probs))

    texts = [f"{p['problem']} {p['potential_automation']}" for p in probs]
    log.info("Loading embedding model %s ...", args.model)
    embedder = SentenceTransformer(args.model)
    embeddings = embedder.encode(texts, show_progress_bar=True, normalize_embeddings=True)

    log.info("Clustering with HDBSCAN (min_cluster_size=%d) ...", args.min_cluster_size)
    clusterer = hdbscan.HDBSCAN(min_cluster_size=args.min_cluster_size, metric="euclidean")
    labels = clusterer.fit_predict(embeddings)

    n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
    n_noise = int(np.sum(labels == -1))
    log.info("Found %d clusters, %d noise points", n_clusters, n_noise)

    oai_client = OpenAI(api_key=OPENAI_API_KEY)
    clusters = []
    for cid in sorted(set(labels)):
        if cid == -1:
            continue
        members = [probs[i] for i, l in enumerate(labels) if l == cid]
        name = name_cluster([m["problem"] for m in members], oai_client, IDEATE_MODEL)
        clusters.append({
            "id": int(cid),
            "name": name,
            "member_count": len(members),
            "members": [m["doc_id"] for m in members],
            "distinct_authors": len(set(m.get("doc_id","").split(":")[0] for m in members)),
            "distinct_sources": list({m["doc_id"].split(":")[0] for m in members}),
            "avg_pain": round(sum(m["pain_level"] for m in members) / len(members), 2),
            "user_types": list({m["user_type"] for m in members}),
            "sample_problems": [m["problem"] for m in members[:CLUSTER_REVIEW_SAMPLES]],
            "sample_workarounds": [m["current_workaround"] for m in members[:CLUSTER_REVIEW_SAMPLES]],
            "search_queries": list({m["likely_search_query"] for m in members}),
        })

    output = {"clusters": clusters, "noise_count": n_noise, "total_problems": len(probs)}
    CLUSTERS_PATH.write_text(json.dumps(output, indent=2), encoding="utf-8")

    # ── Manual review printout ────────────────────────────────────────────────
    print(f"\n{'='*60}")
    print(f"CLUSTER REVIEW — {n_clusters} clusters ({n_noise} noise)")
    print(f"{'='*60}")
    for c in sorted(clusters, key=lambda x: -x["member_count"])[:30]:
        print(f"\n[{c['id']}] {c['name']}  (n={c['member_count']}, pain={c['avg_pain']})")
        for sp in c["sample_problems"]:
            print(f"  • {sp[:100]}")
    print(f"\nOutput: {CLUSTERS_PATH}")
    print("⚠️  Inspect clusters above before running score.py")

if __name__ == "__main__":
    main()
```

---

### Stage 4 — Scoring

#### [NEW] `src/score.py`

```python
"""Score clusters by weighted problem-quality metrics (Stage 4).

  python -m src.score

Reads:  data/clusters.json  +  data/problems.jsonl
Writes: data/scored.csv
"""
from __future__ import annotations

import json, logging
from datetime import datetime, timezone

import pandas as pd

from .config import CLUSTERS_PATH, PROBLEMS_PATH, SCORED_PATH

log = logging.getLogger(__name__)

WEIGHTS = {
    "frequency":         0.25,
    "severity":          0.20,
    "recurrence":        0.15,
    "growth":            0.15,
    "source_diversity":  0.10,
    "existing_gap":      0.10,
    "specificity":       0.05,
}

def _growth_score(dates: list[str]) -> float:
    """Simple recency weighting: newer = higher score."""
    now = datetime.now(timezone.utc).timestamp()
    if not dates:
        return 0.0
    scores = []
    for d in dates:
        try:
            ts = datetime.fromisoformat(d.replace("Z", "+00:00")).timestamp()
            age_days = (now - ts) / 86400
            scores.append(max(0, 1 - age_days / 730))  # decay over 2 years
        except Exception:
            scores.append(0.3)
    return sum(scores) / len(scores)

def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    data = json.loads(CLUSTERS_PATH.read_text(encoding="utf-8"))
    probs_by_id = {
        p["doc_id"]: p
        for line in PROBLEMS_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip()
        for p in [json.loads(line)]
    }

    rows = []
    for c in data["clusters"]:
        members = [probs_by_id[m] for m in c["members"] if m in probs_by_id]
        if not members:
            continue

        n = len(members)
        # Normalised sub-scores (0–1)
        freq_score       = min(n / 30, 1.0)
        severity_score   = (sum(m["pain_level"] for m in members) / n - 1) / 4
        recurrence_score = sum(1 for m in members if m["frequency"] == "recurring") / n
        growth_score     = _growth_score([m.get("created_at","") for m in members
                                          if m.get("created_at")])
        src_div_score    = min(len(c["distinct_sources"]) / 2, 1.0)
        gap_score        = 1 - sum(1 for m in members if m["existing_tools_mentioned"]) / n
        specificity      = sum(m["confidence"] for m in members) / n

        composite = (
            WEIGHTS["frequency"]        * freq_score +
            WEIGHTS["severity"]         * severity_score +
            WEIGHTS["recurrence"]       * recurrence_score +
            WEIGHTS["growth"]           * growth_score +
            WEIGHTS["source_diversity"] * src_div_score +
            WEIGHTS["existing_gap"]     * gap_score +
            WEIGHTS["specificity"]      * specificity
        )

        rows.append({
            "cluster_id": c["id"],
            "name": c["name"],
            "score": round(composite, 4),
            "members": n,
            "distinct_authors": c["distinct_authors"],
            "distinct_sources": ",".join(c["distinct_sources"]),
            "avg_pain": c["avg_pain"],
            "recurrence_pct": round(recurrence_score * 100, 1),
            "growth": round(growth_score, 3),
            "gap_score": round(gap_score, 3),
            "top_user_types": "; ".join(list({m["user_type"] for m in members})[:3]),
            "search_queries": "; ".join(list({m["likely_search_query"] for m in members})[:5]),
            "top_workarounds": "; ".join(list({m["current_workaround"] for m in members})[:3]),
        })

    df = pd.DataFrame(rows).sort_values("score", ascending=False).reset_index(drop=True)
    df.to_csv(SCORED_PATH, index=False)
    print(df[["name", "score", "members", "avg_pain", "recurrence_pct"]].head(25).to_string())
    print(f"\nOutput: {SCORED_PATH}")

if __name__ == "__main__":
    main()
```

---

### Stage 5 — Existing-Tool Validation (Brave Search)

#### [NEW] `src/validate.py`

```python
"""Check existing tools via Brave Search API for top clusters (Stage 5).

  python -m src.validate [--top-n 25]

Reads:  data/scored.csv
Writes: data/validated.csv  (adds: brave_results, existing_tools_found, adsense_score columns)
"""
from __future__ import annotations

import argparse, json, logging, time

import httpx
import pandas as pd

from .config import BRAVE_API_KEY, SCORED_PATH, USER_AGENT

log = logging.getLogger(__name__)
BRAVE_URL = "https://api.search.brave.com/res/v1/web/search"
VALIDATED_PATH = SCORED_PATH.parent / "validated.csv"


def brave_search(query: str, client: httpx.Client, count: int = 5) -> list[dict]:
    headers = {
        "Accept": "application/json",
        "Accept-Encoding": "gzip",
        "X-Subscription-Token": BRAVE_API_KEY,
    }
    try:
        r = client.get(BRAVE_URL, params={"q": query, "count": count}, headers=headers, timeout=10)
        if r.status_code == 200:
            return r.json().get("web", {}).get("results", [])
        log.warning("Brave %s: %s", r.status_code, r.text[:100])
    except Exception as exc:
        log.error("Brave search error: %s", exc)
    return []


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--top-n", type=int, default=25)
    args = ap.parse_args()

    df = pd.read_csv(SCORED_PATH).head(args.top_n)
    results = []

    with httpx.Client(headers={"User-Agent": USER_AGENT}, follow_redirects=True) as client:
        for _, row in df.iterrows():
            queries = [q.strip() for q in str(row["search_queries"]).split(";")][:2]
            all_hits = []
            for q in queries:
                hits = brave_search(f"{q} tool online free", client)
                all_hits.extend(hits)
                time.sleep(1.1)  # stay within free tier rate limit

            tool_names = [h.get("title","") for h in all_hits[:5]]
            tool_urls  = [h.get("url","") for h in all_hits[:5]]

            results.append({
                **row.to_dict(),
                "brave_top_results": "; ".join(tool_names),
                "brave_top_urls": "; ".join(tool_urls),
                "existing_tools_found": len(all_hits),
                # adsense_score: weaker existing tools = higher SEO opportunity
                "adsense_opportunity": "high" if len(all_hits) < 3 else "medium" if len(all_hits) < 6 else "low",
            })
            log.info("✓ %s  →  %d results found", row["name"], len(all_hits))

    out = pd.DataFrame(results).sort_values("score", ascending=False)
    out.to_csv(VALIDATED_PATH, index=False)
    print(out[["name","score","existing_tools_found","adsense_opportunity"]].to_string())
    print(f"\nOutput: {VALIDATED_PATH}")

if __name__ == "__main__":
    main()
```

> [!NOTE]
> Brave Search free tier allows **2,000 queries/month**. With 25 clusters × 2 queries each = 50 queries. Well within limits.

---

### Stage 6 — Solution Generation & Report

#### [NEW] `src/ideate.py`

```python
"""Generate micro-SaaS / free-tool opportunities for top clusters (Stage 6).

  python -m src.ideate [--top-n 20]

Reads:  data/validated.csv  +  data/problems.jsonl  +  data/clusters.json
Writes: data/report.md  +  data/report.csv
"""
from __future__ import annotations

import argparse, json, logging
from pathlib import Path

import pandas as pd
from openai import OpenAI
from tqdm import tqdm

from .config import (
    CLUSTERS_PATH, IDEATE_CACHE_DIR, IDEATE_MODEL,
    OPENAI_API_KEY, PROBLEMS_PATH, REPORT_CSV_PATH, REPORT_MD_PATH,
)

log = logging.getLogger(__name__)
VALIDATED_PATH = REPORT_MD_PATH.parent / "validated.csv"

IDEATE_SYSTEM = """\
You are a micro-SaaS / free-tool opportunity analyst for an indie developer.
The developer wants to build free web tools (converters, checkers, diff tools, validators)
monetized by Google AdSense, OR small paid SaaS tools.

Given a validated developer pain cluster, generate ONE concrete opportunity.
Reject anything requiring: large capital, regulatory approval, network effects,
proprietary datasets, or >2 weeks to build MVP.
Reject all cliché AI-wrapper ideas (AI email assistant, AI meeting summarizer, etc.).
Focus on standalone utility tools developers find via Google search.

Respond in JSON with these exact keys:
{
  "opportunity_name": str,
  "problem_summary": str,
  "why_exists": str,
  "current_workaround": str,
  "existing_products": [str],
  "gap": str,
  "mvp_description": str,
  "build_complexity": "low|medium|high",
  "target_user": str,
  "monetization": str,
  "content_ideas": [str],
  "paid_saas_score": int,    // 1–10
  "adsense_score": int,      // 1–10
  "confidence_pct": int      // 0–100
}
"""

def ideate_cluster(cluster: dict, problems: list[dict], brave_row: dict,
                   client: OpenAI) -> dict | None:
    cache_path = IDEATE_CACHE_DIR / f"cluster_{cluster['id']}.json"
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    if cache_path.exists():
        return json.loads(cache_path.read_text(encoding="utf-8"))

    evidence = "\n".join(
        f"- [{p['user_type']}] {p['evidence_quote']} (pain={p['pain_level']})"
        for p in problems[:10]
    )
    existing = brave_row.get("brave_top_results", "Unknown")
    workarounds = "; ".join({p["current_workaround"] for p in problems[:5] if p.get("current_workaround")})

    user_msg = f"""
Cluster: {cluster['name']}
Members: {cluster['member_count']} problems from {cluster.get('distinct_sources',[])}
Avg pain level: {cluster['avg_pain']} / 5
Search queries people use: {', '.join(cluster.get('search_queries',[])[:3])}
Existing tools found (Brave Search): {existing}
Current workarounds: {workarounds}

Sample evidence:
{evidence}
"""
    try:
        resp = client.chat.completions.create(
            model=IDEATE_MODEL,
            messages=[
                {"role": "system", "content": IDEATE_SYSTEM},
                {"role": "user", "content": user_msg},
            ],
            response_format={"type": "json_object"},
            temperature=0.3,
        )
        result = json.loads(resp.choices[0].message.content or "{}")
        cache_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
        return result
    except Exception as exc:
        log.error("ideate error cluster=%d: %s", cluster["id"], exc)
        return None


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--top-n", type=int, default=20)
    args = ap.parse_args()

    val_df = pd.read_csv(VALIDATED_PATH).head(args.top_n)
    clusters_data = json.loads(CLUSTERS_PATH.read_text(encoding="utf-8"))
    clusters_by_id = {c["id"]: c for c in clusters_data["clusters"]}
    probs_by_id = {
        p["doc_id"]: p
        for line in PROBLEMS_PATH.read_text(encoding="utf-8").splitlines() if line.strip()
        for p in [json.loads(line)]
    }

    oai = OpenAI(api_key=OPENAI_API_KEY)
    report_rows = []
    md_sections = ["# MicroSaaS Opportunity Report\n\n"]

    for rank, (_, row) in enumerate(val_df.iterrows(), 1):
        cid = int(row["cluster_id"])
        cluster = clusters_by_id.get(cid)
        if not cluster:
            continue
        member_probs = [probs_by_id[m] for m in cluster["members"] if m in probs_by_id]
        result = ideate_cluster(cluster, member_probs, row.to_dict(), oai)
        if not result:
            continue

        # Markdown section
        md_sections.append(f"""---
## #{rank}  {result.get('opportunity_name', cluster['name'])}

**Problem score:** {row['score']:.3f} | **Evidence:** {cluster['member_count']} docs | **Pain:** {cluster['avg_pain']}/5
**Paid-SaaS score:** {result.get('paid_saas_score','?')}/10 | **AdSense score:** {result.get('adsense_score','?')}/10 | **Confidence:** {result.get('confidence_pct','?')}%
**Build complexity:** {result.get('build_complexity','?')} | **Existing tools SEO:** {row.get('adsense_opportunity','?')}

**Why it exists:** {result.get('why_exists','')}
**Current workaround:** {result.get('current_workaround','')}
**Existing products:** {', '.join(result.get('existing_products',[]))}
**Gap:** {result.get('gap','')}

**MVP (1–2 week build):** {result.get('mvp_description','')}
**Target user:** {result.get('target_user','')}
**Monetization:** {result.get('monetization','')}
**Content ideas:** {', '.join(result.get('content_ideas',[]))}

**Search queries:** {row.get('search_queries','')[:200]}
**Top existing tools found:** {row.get('brave_top_results','')[:200]}

""")
        report_rows.append({
            "rank": rank,
            "name": result.get("opportunity_name",""),
            "problem_score": row["score"],
            "members": cluster["member_count"],
            "avg_pain": cluster["avg_pain"],
            "paid_saas_score": result.get("paid_saas_score"),
            "adsense_score": result.get("adsense_score"),
            "build_complexity": result.get("build_complexity"),
            "adsense_opportunity": row.get("adsense_opportunity"),
            "confidence_pct": result.get("confidence_pct"),
            "mvp": result.get("mvp_description","")[:200],
            "search_queries": row.get("search_queries","")[:200],
        })
        log.info("#%d %s", rank, result.get("opportunity_name",""))

    REPORT_MD_PATH.write_text("\n".join(md_sections), encoding="utf-8")
    pd.DataFrame(report_rows).to_csv(REPORT_CSV_PATH, index=False)
    print(f"\nReport: {REPORT_MD_PATH}")
    print(f"CSV:    {REPORT_CSV_PATH}")

if __name__ == "__main__":
    main()
```

**Cost estimate Stage 6:** 20 clusters × ~2,000 tokens input ≈ 40K tokens ≈ **~$0.006**. Negligible.

**Total estimated LLM cost for the whole experiment: ~$0.35**

---

### Stage 7 — Notebook

#### [MODIFY] `lab.ipynb` (existing)

Add orchestration cells in order:
1. Config check + `.env` validation cell
2. Collection status cell (`inspect_raw` stats)
3. Extraction cell (`--limit 50` first, then full)
4. Cluster review cell (visual table of cluster names + sizes)
5. Score review cell (top-25 table)
6. Validation cell (Brave results per cluster)
7. Report cell (render `report.md` inline)

Logic stays in `src/`. Notebook imports and calls module `main()` functions or reads output files.

---

## Data Flow Summary

```
data/
  raw.jsonl           ← Stage 1 output (~1,500–3,000 docs)
  problems.jsonl      ← Stage 2 output (~500–900 extracted problems)
  clusters.json       ← Stage 3 output (~80–120 clusters)
  scored.csv          ← Stage 4 output (all clusters, ranked)
  validated.csv       ← Stage 5 output (top 25 + Brave results)
  report.md           ← Stage 6 output (top 20 opportunities)
  report.csv          ← Stage 6 output (same, tabular)
  cache/
    extract/          ← LLM extraction cache (by doc_id)
    ideate/           ← LLM ideation cache (by cluster_id)
```

---

## Verification Plan

### After each stage

| Stage | Command | What to check |
|---|---|---|
| 0 (env) | `python -m src.collect --keywords test --dry-run` | Runs without import errors |
| 1 pilot | `python -m src.inspect_raw --n 25` | 25–50 docs, mix of hn/github, on-topic |
| 1 full | `python -m src.inspect_raw --n 25` | 1,500+ docs, keyword distribution |
| 2 (50 docs) | Print first 20 problems.jsonl lines | Are problems concrete? Filter rate <80%? |
| 3 (cluster) | Review printed cluster table | ≥10 clusters with sensible names |
| 4 (score) | Print top 25 from scored.csv | Top entries feel like real recurring pain |
| 5 (validate) | Print validated.csv top 20 | Brave results show real competing tools exist |
| 6 (ideate) | Read report.md top to bottom | No clichés; ideas are buildable by one person |

### Automated Tests

```bash
# Dry-run (always safe — no API calls)
.venv\Scripts\python -m src.collect --keywords csv --dry-run

# Smoke import test
.venv\Scripts\python -c "from src import config, schema, extract, cluster, score, validate, ideate; print('imports OK')"
```

### Manual Verification (Final)

For `data/report.md` top 20:
1. Apply all 6 owner tests to each entry
2. Mark pass/fail
3. Count passes — target ≥ 8 of 20 (recorded in `PASS_FAIL.md`)

---

## Execution Order

```mermaid
flowchart LR
    A["Day 1\nCreate .env\nPilot collect\n25 docs/niche\nInspect"] --> B["Day 2\nScale collect\n500/niche\nInspect raw"]
    B --> C["Day 3 AM\nextract.py 50 docs\nInspect + tune prompt"] --> D["Day 3 PM\nextract.py full\ncluster.py\nInspect clusters"]
    D --> E["Day 4\nscore.py\nvalidate.py\nReview scored+validated"] --> F["Day 5\nideate.py\nRead report.md\nApply 6 tests"]
    F --> G["Go / No-go\nvs PASS_FAIL.md"]
```

> [!TIP]
> Total wall-clock time per stage is dominated by API rate limits (GitHub 30 req/min, HN free). With 3 niches × 500 docs each = ~1,500 docs, expect collection to take **~2–3 hours** spread across the day.
