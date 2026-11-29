# Micro-SaaS Discovery Architecture

**Reviewed November 23, 2026**

This repository turns public discussions into evidence-backed product leads. The immediate product goal is a short list of tools worth validating with real users. The two tracks share the same pipeline and apply different standards for market demand.

| Track | What it looks for | What can support a ranked recommendation |
| --- | --- | --- |
| Developer micro-SaaS | Recurring development and technical operations workflows with a specific user, trigger, and costly workaround | Independent problem evidence and reviewed paid demand for that workflow |
| General-audience tools | Everyday and non-developer professional tasks that a small utility can make easier | Independent problem evidence and reviewed search or paid demand for the task |

## What runs today

`python -m src.collect` collects evidence into a local JSONL file. `python -m src.discover --track developer` or `--track general` runs the active discovery workflow. `python -m src.generate_general_report` uses the same workflow with the general track as its default. The older standalone extraction, clustering, validation and ideation commands remain available as experimental paths. Use the track-specific reports for new product decisions.

```mermaid
flowchart TD
    A["GitHub, Hacker News, web collection"] --> B["Raw documents in data/raw.jsonl"]
    X["Curated JSONL input"] --> C["Select track and deduplicate"]
    B --> C
    C --> D["Extract one problem and verify the source quote"]
    D --> E["Embed and cluster by user, task and trigger"]
    E --> F{"At least two distinct authors and discussions?"}
    F -->|No| G["Retain as an unconfirmed lead"]
    F -->|Yes| H["Generate track-specific hypotheses"]
    H --> I["Find competitors and substitutes"]
    I --> J["Critique and assess differentiation"]
    J --> K["Scope MVP and distribution when applicable"]
    K --> L["Apply decision gates and score"]
    J -->|"No defensible differentiation"| L
    M["Reviewed market evidence"] --> L
    G --> N["Track artifacts and report"]
    L --> N
    D -.-> P["Local JSON stage cache"]
    H -.-> P
    I -.-> P
    J -.-> P
    K -.-> P
```

| Layer | Code | Current behavior |
| --- | --- | --- |
| Collection | [collect.py](src/collect.py), [GitHub](src/collect_github.py), [Hacker News](src/collect_hn.py), [web collector](src/collect_general.py) | Searches a keyword and pain-phrase plan. Normalizes records with an ID, text, URL, author, date and query provenance. Appends previously unseen IDs to `data/raw.jsonl`. |
| Input selection and extraction | [discover.py](src/discover.py), [extract.py](src/extract.py) | Defaults to GitHub and HN for developer discovery and the other saved sources for general discovery. `--raw` supplies a curated corpus. The LLM extracts a problem and proposed evidence quote. Discovery keeps accepted records with a matching quote of at most 25 words, a URL and a nonempty problem. |
| Grouping | [discover.py](src/discover.py) | Embeds user type, problem and trigger using a local SentenceTransformer. The default is BGE Small with complete-linkage cosine clustering at 0.30. Groups become eligible from two distinct authors and discussion keys. Singletons remain visible in cluster artifacts. |
| Ideation | [hypothesize.py](src/pipeline/hypothesize.py), [pipeline schemas](src/pipeline/schema.py) | Processes up to `--top-n` eligible groups. The developer prompt asks for three to five hypotheses across at least three archetypes. The general prompt can return zero to three. Up to eight representative evidence records enter the hypothesis context. |
| Evaluation | [orchestrator.py](src/pipeline/orchestrator.py), [competitors.py](src/pipeline/competitors.py) | Searches for alternatives using Brave when its API key is configured and a DDGS-backed search otherwise. It then runs critique, differentiation, and, where viable, an MVP and a distribution plan. Most work is serial. |
| Decision and reporting | [decision.py](src/pipeline/decision.py), [orchestrator.py](src/pipeline/orchestrator.py) | Applies explicit gates, then calculates a weighted score. Missing competitor evidence, unresolved critique, missing MVP or distribution work, or missing reviewed market evidence can put a candidate on hold. A credible candidate needs an MVP estimate within 14 days. |
| Provider and diagnostics | [config.py](src/config.py), [rate_limit.py](src/rate_limit.py), [logging_config.py](src/logging_config.py) | One provider client per discovery run. Extraction and ideation models can differ within that provider. The completion wrapper handles short provider-requested cooldowns and logs stage, token usage and sanitized error classifications. |

### Data and recovery

- `data/raw.jsonl` is the collected input. [Document](src/schema.py) includes `discussion_url` for identifying related entries where the collector supplies it. Older records can lack parent-thread provenance.
- `data/cache/` stores extraction, hypotheses and evaluation artifacts. Extraction and tracked hypotheses use input, model and prompt data in their keys. Downstream evaluation mostly uses the opportunity ID, so a stage prompt change may require `--force` for that comparison.
- `data/discovery/<track>/` holds `problems.jsonl`, `clusters.json`, `report.md`, and `scores.csv`. The CLI writes these to a fixed path near the end of the run. A stopped run can leave a previous report on disk even when it has cached new work.
- `--market-evidence` accepts reviewed observations keyed by opportunity ID. Each entry has `basis`, `url`, and `observation`. Search demand qualifies for general utilities. Paid demand is required for the developer track. [Market evidence schema](src/pipeline/schema.py)
- Restarting without `--force` reuses completed stage caches. There is currently no run manifest or explicit checkpoint that records the status of every candidate.

## What the observed runs tell us

| Observation | Implication |
| --- | --- |
| The saved corpus has 679 documents. GitHub contributes 325 and Hacker News 325. Reddit and Quora together contribute 29. | The default general track has far less source coverage. Broader problem discovery needs a curated general corpus before a generation benchmark can answer much about that track. |
| The saved developer report inputs show 50 documents, 12 grounded problems and two eligible groups. A later diagnostic log shows 27 grounded problems and five eligible groups in a different run. | Record run identity and inputs alongside every report. A report and a log can describe different runs today. |
| The later diagnostic log contains ten Groq `json_validate_failed` errors and seven completion `429` events. Groq reported an 8,000 token-per-minute ceiling. | JSON reliability and throughput are separate problems. The logs establish provider-side JSON validation failures. They leave the exact prompt or completion-cap cause unconfirmed. |
| A competitor URL is marked search-verified when the URL matches a returned hit. | A returned URL establishes search provenance. Claims about price, feature gaps and workflow fit still need excerpts from the actual page. |
| Multi-stage evaluation can call five LLM stages per candidate after hypothesis generation, plus search. | Three groups with five candidates each can plan up to 75 evaluation calls before any retries. Triage and early exits reduce cost more directly than a blanket model upgrade. |

## Proposed architecture

Keep the Python CLI and Pydantic contracts. Evolve the file-based workflow into a resumable research pipeline with explicit evidence and stage outcomes.

```mermaid
flowchart LR
    A["Curated corpus"] --> B["Verified problem evidence"]
    B --> C["Problem shortlist"]
    C --> D["Model-generated product hypotheses"]
    D --> E["Grounded competitor and demand research"]
    E --> F["Review and decision"]
    S["Run manifest, stage state and provider telemetry"] -.-> B
    S -.-> D
    S -.-> E
    S -.-> F
```

| Priority | Change | How to verify it |
| --- | --- | --- |
| 1. Recoverable runs | Introduce a run ID and manifest with corpus digest, track, settings, model snapshots and prompt versions. Persist completed stages and generate a clearly labeled partial report when a run stops. Use atomic file writes first. Add transactional storage when concurrent writers require it. | Interrupt a run after candidate evaluation, resume it, and confirm completed provider calls are reused. Confirm a partial report cannot be mistaken for a complete one. |
| 2. Reliable provider calls | Add provider- and model-specific token pacing before requests, with usage reconciliation and bounded retries. Track rate limits separately for completions and search. Introduce schema-constrained responses for supported models and classify malformed output, refusals and truncation explicitly. | Replay sustained token pressure and each failure type. Confirm cooldowns preserve progress, malformed responses never produce ranked results, and valid responses stay decodable. |
| 3. Evidence that supports decisions | Preserve canonical discussion IDs, authored excerpts and fetch status. Group by the same user job and trigger. Store fetched competitor or market evidence with a URL, date, excerpt and the specific claim it supports. Keep missing evidence visible in the decision record. | Hand-label a sample from each track. Check quote accuracy, group precision and whether each material market claim is supported by its cited source. |
| 4. Spend model effort where it helps | Use a lower-cost model for extraction. Shortlist problem groups before ideation, promote a small number of candidates into full evaluation and reserve the stronger model for synthesis and difficult critiques. | Compare against the current Groq baseline on identical problem groups. Measure valid response rate, cost and latency, plus the number of proposals that pass owner review. |

### Product tradeoffs

- **Developer track:** start with one narrow workflow. Look for the repeated cost of the workaround, current tools or spend, and a clear buyer. Compare the proposal to a script, an open-source project, and a feature in a platform the user already uses.
- **General track:** start with a defined audience and a task with a clear before and after. Measure search intent and the quality of existing answers independently of reported pain. A free tool’s acquisition case needs evidence of demand, while a paid utility needs evidence of willingness to pay.
- **Across both:** distinguish a grounded problem, a proposed solution and reviewed market evidence. Show the cheapest validation test and the evidence still missing for each candidate.

## Paid model pilot

**Recommendation:** try the direct OpenAI API with GPT-5.4 mini for extraction and GPT-5.4 for hypothesis generation and evaluation. Keep Groq GPT-OSS 120B as the baseline. This is a comparison to run on this project’s examples, with the same evidence and evaluation rubric.

Published standard text rates checked November 23, 2026, in USD per million tokens. The example uses 100,000 uncached input tokens and 30,000 billed output tokens. Taxes, search, and retry costs are excluded.

| Role | Provider and model | Input | Output | Example |
| --- | --- | ---: | ---: | ---: |
| Baseline | Groq `openai/gpt-oss-120b` | $0.15 | $0.60 | $0.03 |
| Extraction pilot | OpenAI `gpt-5.4-mini-2026-03-17` | $0.75 | $4.50 | $0.21 |
| Synthesis pilot | OpenAI `gpt-5.4-2026-03-05` | $2.50 | $15.00 | $0.70 |

[Groq model pricing](https://console.groq.com/docs/model/openai/gpt-oss-120b) · [OpenAI mini model and pricing](https://developers.openai.com/api/docs/models/gpt-5.4-mini) · [OpenAI GPT-5.4 model and pricing](https://developers.openai.com/api/docs/models/gpt-5.4)

### Configure a smoke run

Use a dedicated OpenAI API project with billing and an available project API key. Store the key as `OPENAI_API_KEY` in your ignored `.env` file or inject it through your environment. Keep credentials out of commands, logs and tracked files. Check your project limits in the provider console. [OpenAI production setup](https://developers.openai.com/api/docs/guides/production-best-practices)

The command sets both model IDs so model tags from another provider in your local environment cannot be selected. Chat Completions support for these two snapshots is documented. The adapter sends `max_completion_tokens` instead of the legacy cap and uses `reasoning_effort=none` by default so the existing temperature settings are supported. Schema-constrained output remains a proposed improvement and the current stages still request JSON mode. [OpenAI model compatibility](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.4) · [Chat Completions reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)

```bash
LLM_PROVIDER=openai EXTRACT_MODEL=gpt-5.4-mini-2026-03-17 \
  python -m src.discover --track developer --limit 20 --top-n 1 \
  --model gpt-5.4-2026-03-05 --log-level DEBUG \
  --log-file data/discovery/developer/openai-pilot.log
```

This writes the standard developer report paths. Preserve any baseline reports you want to compare before running it. Twenty raw documents can produce zero eligible groups. For a meaningful smoke run, use `--raw` with a curated sample that covers a recurring workflow. The smoke run checks the provider and pipeline path. An idea-quality comparison needs frozen problem groups. Live model access has yet to be confirmed for the configured account.

### Decide whether to keep the paid model

1. Freeze a small reviewed corpus for each track and record the model snapshots, input digest and prompts. Start with a short list of verified problem groups that can produce a manageable set of candidates.
2. Compare extraction on the same source records, then compare ideation on the same verified problem groups. Hold competitor evidence fixed during the model comparison so that search variation cannot drive the result.
3. Review outputs blind using the six questions in [PASS_FAIL.md](PASS_FAIL.md). Preserve the existing target of eight passing opportunities in the top 20 for a full evaluation. For the smoke run, record individual outcomes without claiming the experiment passed.
4. Record exact-quote accuracy, independently corroborated groups, valid structured responses, repeated or unsupported ideas, and cost and elapsed time per owner-approved candidate. Set a pilot budget before the comparison and use separate run artifacts. The current CLI has no hard dollar cap.
5. Keep the paid tier where it improves the number or quality of usable opportunities. Address weak source coverage, duplicate groups and unsupported market claims in the pipeline.

## First implementation milestone

Make one niche run repeatable and reviewable end to end. A successful milestone produces a named run, survives a forced interruption, recovers from transient provider limits, publishes a partial or complete report explicitly, and gives every candidate a traceable decision. Compare the two model configurations on that run before expanding collection or increasing spend.
