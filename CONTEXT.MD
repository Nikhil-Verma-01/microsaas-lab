# PROJECT_CONTEXT.md

> Read this file fully before writing any code. It explains what the owner is building, why, what already exists, the decisions already made, and what to build next. If something here conflicts with a later instruction from the owner, the owner's instruction wins. Ask before making large architectural changes.

---

## 1. One-paragraph summary

The owner is building a **research engine that discovers credible micro-SaaS opportunities** from real-world evidence (GitHub issues, Hacker News, selected web sources). The immediate, urgent purpose is to **find a few well-validated micro-SaaS / free-tool ideas that the owner will build and monetize with Google AdSense**. The long-term vision is a full product (REST API, then an MCP server usable from ChatGPT/Claude) with strong capabilities. **But the current phase is a small, one-week experiment** whose only goal is to answer one question:

> Does an evidence → problem → cluster → score → solution pipeline produce ideas the owner would actually consider building?

Do **not** build the full product, API, or MCP server yet. Prove the intelligence loop first; wrap it afterwards.

---

## 2. Goals and non-goals

### Goals (current phase)
- Collect 500–1,000 carefully selected pieces of evidence for **one niche**.
- Extract concrete problems from them with an LLM.
- Cluster similar problems, validate and score the clusters.
- Only then ask an LLM to propose micro-SaaS solutions, for the top clusters.
- Output a ranked **Top 10 opportunities** report with evidence links.
- Let the owner manually judge the top ~20 with six tests (Section 7) and decide go / no-go.

### Non-goals (for now)
- No FastAPI, PostgreSQL, pgvector, Docker, auth, queues, or dashboards.
- No MCP server. No UI.
- No "scrape everything" / million-document crawls.
- No auto-generated content sites (e.g. "Reddit complaints → 500 AI articles"). This is explicitly the direction to avoid (Section 6).
- No Reddit scraping (Section 6).

### Decision gate after the experiment
Proceed to a REST API → MCP wrapper only if: (1) at least ~8 of the top 20 ideas pass the owner's six tests, (2) the owner would rerun the engine for new niches, (3) the owner wants other people/tools to call it. Otherwise the notebook/scripts have done their job.

---

## 3. Why quality is the whole game

A naive prompt such as "give me 20 micro-SaaS ideas from Reddit" returns LLM clichés (AI meeting summarizer, AI email assistant, AI resume builder, AI note-taking app). That is a **failure condition**: if the top results look like that, the intelligence layer is not working and architecture does not matter.

The correct data flow is:

```
Internet evidence → Problem → Validation → Opportunity → LLM → Solution
```

**Never** let the LLM invent ideas directly (`LLM → idea`). Solutions are generated only from validated, evidence-backed problems.

A "credible idea" looks like this (target output shape):

```
Problem:             Freelance developers repeatedly struggle with X
Who:                 Freelance developers using Y
Evidence:            27 independent complaints across 4 communities
Current workaround:  Z
Existing solutions:  A / B / C
Gap:                 None handle ___
Potential micro-SaaS: ___
Why now:             Mentions up 3.2x
Build complexity:    Low
Traffic potential:   Medium/high
Monetization:        ___
Confidence:          82%
```

Note: some of the best opportunities are phrased neutrally ("I currently export X into Y and manually reconcile it every week"), so do not rely on sentiment alone.

---

## 4. The monetization angle (important, shapes scoring)

The owner wants to run the result **for AdSense**. AdSense pays on **free search traffic**, so a paid-subscription SaaS and an AdSense site are different businesses. The best fit is usually:

- a **free, useful web tool** people find through Google (converters, checkers, calculators, diff tools, generators), **plus**
- **original, genuinely useful content** around it (guides, comparisons, checklists, how-tos).

Example: research finds "developers struggle comparing OpenAPI versions" → build an OpenAPI diff tool and write original content such as "how to compare OpenAPI specs" and "breaking-change checklist".

Therefore every opportunity gets **two tags**, because pain evidence does not equal search demand:
- **Paid-SaaS potential** (pain, willingness to pay, gap vs existing tools)
- **AdSense/SEO potential** (is there a searchable query people type into Google; decent volume; weak top results such as old tools, thin pages, enterprise-bloated sites; an audience advertisers pay for, e.g. developers and finance)

An idea with strong pain but no search demand = good paid SaaS, bad AdSense site. Surface this explicitly.

---

## 5. Pipeline design

```
Query/Niche keywords
      │
      ▼
Source collection        (GitHub issues, Hacker News, + selected web pages)
      │
      ▼
Raw evidence store       (data/raw.jsonl)           ← IMPLEMENTED
      │
      ▼
Problem extraction (LLM, Pydantic schema)           ← NEXT
      │
      ▼
Embedding + clustering   (local model + HDBSCAN)
      │
      ▼
Validation + scoring
      │
      ▼
Solution generation (LLM, top clusters only)
      │
      ▼
Top-10 ranked report (with evidence links)
```

Expected funnel: ~500–1,000 documents → ~200 problems → ~50 clusters → ~20 validated problems → ~10 opportunities.

### Stage details

**Stage 1: Discovery.** Find discussions containing potential pain via pain phrases combined with niche keywords ("wish there was", "is there a tool", "manually", "workaround", "takes hours", "every week", etc.). Engagement (GitHub reactions/comments, HN points) is a free demand signal; always store it.

**Stage 2: Problem extraction (LLM).** Per document, extract structured fields. Suggested Pydantic schema (refine after looking at real data):

```python
class ExtractedProblem(BaseModel):
    doc_id: str
    is_real_problem: bool          # false for bug reports, support questions, spam
    tool_shaped: bool              # could a small standalone tool/automation solve it?
    problem: str                   # one sentence, concrete
    user_type: str                 # e.g. "freelance developers", "SMB finance teams"
    frequency: Literal["recurring", "one_off", "unknown"]
    current_workaround: str
    pain_level: int                # 1-5
    existing_tools_mentioned: list[str]
    potential_automation: str
    likely_search_query: str       # what someone would type into Google
    evidence_quote: str            # short verbatim snippet (<= 25 words)
    confidence: float              # 0-1
```
Discard anything with `is_real_problem=false` or `tool_shaped=false`. GitHub issues are mostly bug reports tied to one project; the `tool_shaped` filter is critical.

**Stage 3: Clustering.** Embed `problem` + `potential_automation` text with a local sentence-transformers model (`BAAI/bge-small-en-v1.5` or `all-MiniLM-L6-v2`), cluster with HDBSCAN (or agglomerative), have the LLM name each cluster. Output per cluster: name, member doc ids, distinct authors, distinct sources/communities, user types, pain, recurrence. **Manually check that clusters make sense before moving on**; bad clustering is where this pipeline most often fails silently.

**Stage 4: Validation and problem score.** Start simple (distinct authors, source diversity, recency, average engagement) and do not over-tune weights. Reference weighting from the plan:

| Factor | Weight |
|---|---|
| Frequency | 25% |
| Severity | 20% |
| Recurrence | 15% |
| Growth (mentions over time) | 15% |
| Source diversity | 10% |
| Existing gap | 10% |
| Specificity | 5% |

Validation that matters most: for each top cluster, check **existing tools** (web search "X tool", "X online", read top results with `web_fetch.py`) and **search demand** (Google Trends / Keyword Planner, manual is fine for 15–20 ideas).

**Stage 5: Solution generation.** Only for validated top clusters (15–20). Prompt the LLM with the problem, evidence, existing tools, and gap; ask for MVP, target user, monetization, and a content/SEO angle. Reject generic AI-wrapper clichés.

**Stage 6: Buildability filter.** Reject or heavily penalize ideas needing: large capital, regulatory approval, network effects, proprietary datasets, massive infrastructure, thousands of users before value appears, or complex enterprise sales. Score: Buildability, Distribution, Monetization, Competition, Demand, SEO potential.

### Target report format (per opportunity)

```
#1  <Name>
Problem score / Evidence (N sources) / Independent users / Growth / Buildability /
Monetization / SEO potential / Paid-SaaS score / AdSense score / Confidence
Why it exists · Current workaround · Existing products · Gap
MVP (what a 1–2 week build is) · Target user · Monetization · Content ideas
Evidence links (3–5 URLs)
```
Output as a ranked table/markdown/CSV, not a long essay.

---

## 6. Hard constraints and compliance rules

- **Reddit:** do not scrape it. Per the owner's research notes, Reddit is moving third-party Data API apps to its Developer Platform with remaining public API access scheduled to end around March 2027 (verify current status before relying on this). If Reddit is added later, use a compliant access path only.
- **Scraped content is research input only.** Anything published (for AdSense) must be original, high-quality content. Google AdSense policy warns against scraped or copied content. Never build tooling that republishes source text.
- **Web scraping:** respect robots.txt (already enforced in `web_fetch.py`), avoid sites whose terms forbid scraping, and do not use stealth/anti-bot bypass features casually.
- **Use official APIs wherever they exist** (GitHub, HN Algolia, Stack Overflow). Use Scrapling only for pages without an API and for competitor checks.
- **Secrets:** keep keys in `.env` (git-ignored). Never hardcode or print tokens.
- **Cost control:** the LLM is the only paid component. Cache every LLM response keyed by document id so re-running downstream stages never re-pays for extraction.

---

## 7. How success is judged (manual, by the owner)

For each of the top ~20 opportunities the owner answers:

1. Would I actually build this?
2. Is the problem real?
3. Is there evidence that people repeatedly experience it?
4. Can I build an MVP in 1–2 weeks?
5. Can I realistically acquire traffic?
6. Is there a monetization path?

**Proposed pass rule:** at least 8 of the top 20 pass (owner to confirm or change; record the final rule in `PASS_FAIL.md` before looking at results). If the engine outputs clichés ("AI email assistant"), the extraction prompt or source selection is the first thing to fix, not the architecture.

---

## 8. Current state of the repo

Location: `microsaas-lab/` (Python 3.11+, tested on 3.12).

```
microsaas-lab/
  .env.example          # GITHUB_TOKEN, USER_AGENT, ANTHROPIC_API_KEY
  .gitignore            # .env, data/, caches
  requirements.txt
  README.md
  data/
    raw.jsonl           # collector output (one Document per line, deduped by id)
  src/
    config.py           # paths, env vars, PAIN_PHRASES, text limits
    schema.py           # Document (pydantic) - the normalized evidence record
    text.py             # strip_html, clean_text, quote_if_needed, now_iso
    http_util.py        # get_json: retries, backoff, rate-limit handling
    store.py            # load_ids for dedup
    collect_github.py   # GitHub Search Issues API collector
    collect_hn.py       # Hacker News Algolia API collector
    collect.py          # CLI orchestrator (dedup, per-source limits, dry-run)
    inspect_raw.py      # stats + random sample for manual review
    web_fetch.py        # Scrapling-based fetch + competitor_snapshot()
```

### Document schema (`src/schema.py`)
`id` ("github:<id>" / "hn:<id>"), `source`, `kind` (issue | story | comment | page), `url`, `title`, `text` (cleaned, truncated to 4,000 chars), `author`, `created_at`, `score` (GitHub reactions / HN points), `comments`, `community` (repo full name or "hacker-news"), `query`, `keyword`, `collected_at`.

### CLI
```bash
python -m src.collect --keywords csv excel reconcile --dry-run
python -m src.collect --keywords csv --sources github hn --per-query 20 --max-phrases 4 --limit-per-source 25
python -m src.collect --keywords openapi --sources github --gh-extra "label:enhancement"
python -m src.inspect_raw --n 15
python -m src.web_fetch https://competitor.example/tool
```

### What has been verified
- **GitHub collector:** tested live (unauthenticated); works.
- **Hacker News collector:** tested only against mocked responses (the build sandbox could not reach `hn.algolia.com`). **First real run may need fixes; verify it first.**
- **web_fetch.py / Scrapling:** tested on one real page; works.
- Filters verified: bots, pull requests, and very short items are dropped; HN HTML is cleaned; code fences and issue-template comments are stripped.

### Known findings and gotchas
- **Scrapling needs the extra:** `pip install "scrapling[fetchers]"`. Plain `pip install scrapling` fails on import (`curl_cffi` missing). Plain `Fetcher` needs no browser; only Dynamic/Stealthy fetchers need `scrapling install`. The canonical repo is `D4Vinci/Scrapling`; many forks exist; install from PyPI. Scrapling's API changes between versions, so check its docs if something breaks.
- **GitHub results are noisy.** A pilot sorted by reactions returned off-topic items (firmware issues, slicer tools). Expect many bug reports. Mitigations: `--gh-extra "label:enhancement"`, more specific keywords, and the `tool_shaped` filter at extraction.
- **GitHub Search API:** max 1,000 results per query; 30 req/min with a token, 10/min without; use many specific queries rather than larger limits.
- HN Algolia is free/no-auth; best tags are `ask_hn` and `comment`.
- The same item can match multiple queries; dedup happens in `collect.py` by `id` (first match wins).

---

## 9. What to build next (in order)

Work in small steps. After each, stop and let the owner inspect output.

1. **Verify the HN collector live**; fix any issues.
2. **Pilot run** (~25 docs per source) on the owner's chosen niche; owner reads them by hand via `inspect_raw`.
3. **`src/extract.py`:** LLM problem extraction with the Pydantic schema above.
   - Use structured output / JSON validation; retry on parse failure.
   - Cheapest capable model (e.g. Claude Haiku); provider choice is the owner's (default to Anthropic SDK unless told otherwise).
   - **Cache per `doc_id`** (e.g. `data/cache/extract/<doc_id>.json`).
   - Run on 50 docs first; print outputs for manual review; iterate the prompt; then scale.
   - Write `data/problems.jsonl`.
4. **`src/cluster.py`:** embeddings (local), HDBSCAN, LLM cluster naming → `data/clusters.json`. Include a quick cluster-review printout.
5. **`src/score.py`:** cluster metrics (distinct authors, sources, recency, engagement, growth by date buckets) → simple weighted score → `data/scored.csv`.
6. **Validation helpers:** existing-tool check (search API such as Brave/Serper/Tavily, or manual list of URLs + `competitor_snapshot`), plus a manual search-demand column for Trends/Keyword Planner results.
7. **`src/ideate.py`:** solution generation for top 15–20 clusters only → ranked report (markdown + CSV) in the format of Section 5.
8. A notebook (`notebook.ipynb`) that calls the modules and lets the owner inspect each stage's output. Keep logic in `src/`, orchestration in the notebook.

Optional later: Stack Overflow collector (free API key raises quota); more web sources.

---

## 10. Engineering conventions

- Python 3.11+, type hints, Pydantic v2 models for all structured data.
- Each stage reads the previous stage's file from `data/` and writes its own (`raw.jsonl` → `problems.jsonl` → `clusters.json` → `scored.csv` → report). Stages must be re-runnable independently.
- Keep every record traceable to a source URL; evidence links are required in the final report.
- Prefer small, readable modules over frameworks. No infrastructure until the experiment succeeds.
- Log, don't print, inside library code; CLIs may print summaries.
- No secrets in code or logs.
- Add a minimal test or a mocked-run script for any parser/normalizer you write (the HN collector currently lacks live verification).
- When uncertain about an API (GitHub, Algolia, Scrapling, LLM SDK), check its current docs rather than assuming.

---

## 11. Owner-specific open items (agent should ask, not guess)

- **Niche and keywords for the first run:** not yet chosen (needs 3–5 keywords in one area).
- **LLM provider/model for extraction:** not confirmed.
- **Final pass/fail threshold:** proposed as 8 of top 20; owner to confirm.
- **Search API for the existing-tool check:** undecided (Brave Search, Serper, Tavily, or manual).
- **Whether the end product leans paid SaaS, AdSense tool + content, or both:** the pipeline should score both until decided.

---

## 12. Future (explicitly later) architecture

Only after the experiment passes the decision gate in Section 2:

```
Proven pipeline modules → REST API (FastAPI, e.g. POST /research) → MCP server (thin adapter) → ChatGPT / Claude
```
Example future request:
```json
{ "topic": "developer tools", "goal": "find micro-saas opportunities", "sources": ["github", "web"], "limit": 1000 }
```
Possible later infrastructure: PostgreSQL + pgvector, scheduled re-runs for trend/growth tracking, more sources. The MCP must stay a thin wrapper over an already-working engine. Do not design the full database or MCP now.