# MicroSaaS Lab: Solution and Opportunity Pipeline Redesign

## 1. Purpose

The current MicroSaaS Lab appears to be better at discovering plausible problem statements than at turning those problems into credible product opportunities. The next iteration should focus on the **solution and opportunity synthesis layer**, rather than rebuilding problem discovery from scratch.

The key issues to address are:

- A real problem does not automatically imply a viable product opportunity.
- The generated solution or MVP may already exist in a mature competing product.
- Evidence can be irrelevant to the proposed problem, while confidence scores still look precise.
- AdSense potential, willingness to pay, search demand, and build effort should not be guessed by an LLM and presented as facts.
- A single model generating both a proposal and its justification encourages self-confirmation.

**Design principle:** LLMs generate hypotheses, extract structured evidence, and critique candidates. Deterministic code calculates scores and enforces rejection rules. External factual claims must be tied to inspectable evidence.

---

## 2. Target Outcome

For each discovered problem, the pipeline should answer:

1. Is the problem real, repeated, and important to a recognizable user group?
2. Is the evidence independent, recent, and relevant to this exact problem?
3. What solutions do people already use, including products, open-source tools, native platform features, and manual workarounds?
4. What unmet need remains after accounting for existing alternatives?
5. Is there a narrow, differentiated product wedge?
6. What is the smallest MVP that tests the wedge rather than attempting to build the entire product?
7. Is there a credible path to the first 100 users?
8. Is the product suitable for the intended monetization model, including AdSense where relevant?
9. Can a solo developer build and maintain a useful test version within a realistic time budget?
10. Does the evidence support ranking this as an opportunity, or should the candidate be rejected or marked as uncertain?

The pipeline must be allowed to conclude **“no viable opportunity found”**. It should not be forced to produce a product for every problem.

---

## 3. Proposed End-to-End Architecture

```text
Problem Discovery
      |
      v
Problem Validation
      |
      v
Generate Multiple Solution Hypotheses
      |
      v
Research Existing Solutions and Workarounds
      |
      v
Hostile Solution Critique
      |
      v
Find and Validate a Differentiated Wedge
      |
      v
Design the Smallest Wedge-Testing MVP
      |
      v
Evaluate Distribution and Search Intent
      |
      v
Evaluate Monetization and Economics
      |
      v
Estimate Buildability and Maintenance
      |
      v
Deterministic Evidence-Based Scoring
      |
      v
Rank / Hold for More Evidence / Reject
```

### Four logical engines

#### 1. Discovery Engine

**Input:** GitHub, Hacker News, Reddit, search results, support discussions, and other relevant sources.

**Output:** Candidate problems and source-linked evidence records.

This engine can remain mostly intact if its extracted problems are genuinely relevant. Its outputs should be passed forward as hypotheses, not treated as validated opportunities.

#### 2. Opportunity Engine

**Responsibilities:** Validate problem strength, generate alternative solutions, research competitors, critique candidates, and find a differentiated wedge.

**Output:** A ranked set of solution hypotheses with explicit evidence, unknowns, and rejection reasons.

#### 3. MVP and Validation Engine

**Responsibilities:** Turn a surviving wedge into a small MVP, define a measurable demand test, estimate build effort, and create a concrete acquisition experiment.

**Output:** A testable product hypothesis—not a broad product roadmap.

#### 4. Scoring Engine

**Responsibilities:** Validate evidence links, compute metrics, apply kill gates, calculate scores, and preserve a score breakdown.

**Output:** An auditable decision: **rank, hold, or reject**, with reasons.

---

## 4. Separate Problems from Opportunities

A discovered problem and a product opportunity must be separate data objects. One problem can produce multiple solution candidates, and every candidate can fail independently.

### Problem object

Suggested fields:

```json
{
  "problem_id": "problem_123",
  "title": "A concise problem statement",
  "description": "What users are trying to do and what prevents them",
  "target_users": ["specific user group"],
  "user_job": "The job the user is trying to complete",
  "pain_points": ["specific consequence or friction"],
  "frequency_hypothesis": "daily | weekly | monthly | occasional | one_time | unknown",
  "workarounds": ["observed workaround"],
  "evidence_ids": ["evidence_001", "evidence_002"],
  "validation_status": "unvalidated | validated | weak | rejected",
  "open_questions": ["questions the current evidence cannot answer"]
}
```

### Opportunity candidate object

```json
{
  "opportunity_id": "opportunity_123",
  "problem_id": "problem_123",
  "solution_hypothesis": "A specific way to solve the problem",
  "target_segment": "A narrow, identifiable user segment",
  "primary_workflow": "The one workflow the first version supports",
  "competitor_ids": ["competitor_001"],
  "differentiated_wedge": "The specific underserved use case",
  "mvp_spec_id": "mvp_123",
  "distribution_plan_id": "distribution_123",
  "monetization_assessment_id": "monetization_123",
  "build_estimate_id": "estimate_123",
  "evidence_ids": ["evidence_010"],
  "unknowns": ["unverified assumptions"],
  "status": "candidate | needs_evidence | accepted | rejected"
}
```

Do not collapse several candidate solutions into one record. They need separate research, criticism, scoring, and rejection histories.

---

## 5. Evidence Model and Quality Rules

### 5.1 Evidence must be relevant to the exact claim

For example, evidence about OpenAPI route descriptions must not support a claim about CSV validation merely because both involve developer tooling. Every evidence item should state which claim it supports and why.

Suggested evidence record:

```json
{
  "evidence_id": "evidence_001",
  "url": "https://example.com/source",
  "source_type": "github_issue | discussion | review | competitor_page | pricing_page | search_data | other",
  "published_at": "2026-01-15",
  "retrieved_at": "2026-10-09",
  "claim_supported": "Users struggle with a specific part of the workflow",
  "relevant_quote_or_summary": "Brief grounded summary",
  "relevance_to_claim": "direct | partial | weak",
  "independence_group": "source_or_author_group_1",
  "signals": ["workaround", "repeat_pain", "feature_request"],
  "limitations": ["unknown user count", "unclear recency"]
}
```

### 5.2 Required evidence rules

- Every external factual claim should point to one or more inspectable URLs or evidence IDs.
- Do not count copied posts, mirrors, or repeated references to the same original complaint as independent evidence.
- Record publication date and retrieval date separately.
- Distinguish direct evidence from interpretation and assumptions.
- If a claim cannot be verified, use `unknown` or `unverified`; do not fill the gap with plausible-sounding prose.
- Competitor existence, capabilities, pricing, traffic, search volume, and CPC require source-backed verification where available.
- Preserve negative evidence: existing free tools, native features, low user engagement, weak demand signals, and failed alternatives are useful data.
- Do not convert an absence of evidence into evidence that a market gap exists.

### 5.3 Evidence integrity check

Before scoring, run deterministic checks such as:

1. Does every evidence URL resolve to a stored source record?
2. Is the evidence topic semantically relevant to the problem or claim it is attached to?
3. Are dates present where recency affects the metric?
4. Are near-duplicate sources grouped so they are not counted repeatedly?
5. Are competitor claims supported by competitor-specific sources?
6. Are numerical claims traceable to data rather than model judgment?

If these checks fail, mark the candidate `needs_evidence` or reduce evidence confidence. Do not silently continue as though the data were valid.

---

## 6. Pipeline Stages

## Stage 1 — Validate the Problem

**Goal:** Decide whether the problem has enough evidence to justify solution exploration.

The validator should identify:

- The exact user and the job they are trying to complete.
- Concrete pain and its consequence.
- Evidence of frequency, repeated complaints, or costly workarounds.
- Independent supporting sources.
- Counter-evidence and uncertainty.
- Missing proof that would change the decision.

**Output:** A problem-validation artifact with a `validated`, `weak`, `needs_evidence`, or `rejected` status.

**Gate:** Do not send a weakly supported problem into expensive downstream research simply because the wording sounds compelling.

## Stage 2 — Generate Multiple Solution Hypotheses

Generate three to five genuinely different solution approaches for each validated problem. Avoid producing several cosmetic variations of one idea.

Possible solution types include:

- Browser-based utility.
- CLI or developer workflow tool.
- IDE extension.
- CI/CD integration.
- API or hosted service.
- Platform-specific integration.
- Workflow automation.
- Documentation, template, or guided diagnostic tool.
- Open-source tool with a paid hosted layer.

For every solution, specify:

- Target user and context.
- Triggering moment: when the user needs it.
- Current workaround being replaced.
- Proposed workflow and output.
- Why this approach may be better than alternatives.
- Required integrations and data.
- Biggest assumptions.
- Likely substitutes and competitors to investigate.
- Likely business model, marked as a hypothesis.

At this stage, the model generates **hypotheses**, not validated product recommendations.

## Stage 3 — Research Existing Solutions

Research more than direct branded competitors. Include:

- Direct commercial competitors.
- Open-source projects and libraries.
- Free online utilities.
- Native capabilities in platforms users already use.
- General-purpose products that can perform the same job.
- Manual workflows and common workarounds.
- Newly launched or emerging alternatives where discoverable.

For each alternative, record:

- Product and URL.
- Exact job it solves.
- Feature overlap with the candidate.
- Target users.
- Availability: free, paid, open source, bundled, or unknown.
- Verified pricing and date checked, where available.
- Distribution and ecosystem signals.
- Strengths, limitations, and switching costs.
- Evidence quality and unresolved uncertainties.

Do not conclude that a market gap exists merely because one search query finds no competitor. Research should use several phrasing variants and multiple source types.

## Stage 4 — Hostile Solution Critique

A separate critic should attack each candidate. Its job is not to improve or defend the proposal; it is to find credible reasons the idea will fail.

Questions to answer:

- Does an existing product already solve this well enough?
- Is a free tool or native platform feature sufficient?
- Is the proposed feature easy for an incumbent to add?
- Is the problem too infrequent to support retention or meaningful search traffic?
- Is willingness to pay unsupported?
- Would users need to change an entrenched workflow?
- Is installation or integration friction too high?
- Is the proposed MVP hiding significant security, reliability, or maintenance work?
- Could a general-purpose AI assistant commoditize the feature?
- Is distribution harder than building the software?
- What evidence would falsify the opportunity?

The critic must cite evidence where its claims are factual and label judgment calls explicitly. It should return `survives`, `survives_with_conditions`, `needs_evidence`, or `reject`.

## Stage 5 — Discover and Validate a Differentiated Wedge

Only candidates that survive criticism should proceed.

A wedge is not a feature list or a vague claim such as “simpler,” “AI-powered,” or “more user-friendly.” It is a specific unmet need for a defined group of users in a specific context.

A valid wedge statement should complete this template:

> For **[specific user]** who needs to **[specific job]** in **[specific context]**, existing alternatives fail because **[evidence-backed limitation]**. This product provides **[specific advantage]** without requiring **[important source of friction]**.

The wedge analysis should include:

- The narrow target segment.
- The exact job and context.
- The limitation of existing alternatives.
- Evidence of users experiencing that limitation.
- Why the limitation is meaningful, not merely cosmetic.
- Why the proposed product can address it.
- Whether the advantage can last long enough to test demand.
- The strongest reason the wedge might be false.

If no credible wedge is found, reject the candidate or send it back for more evidence. Do not force a wedge into existence.

## Stage 6 — Design the Smallest Wedge-Testing MVP

Generate the MVP only after a wedge survives. Its purpose is to test the opportunity—not to implement the whole product vision.

Required output:

- Primary user.
- User trigger or entry point.
- Input, core transformation, and output.
- One end-to-end core workflow.
- Minimum functional requirements.
- Explicit non-features.
- Dependencies and integrations.
- Data handling and security requirements.
- Acceptance criteria.
- A success metric tied to the hypothesis.
- A validation method that can happen before full implementation, where possible.
- Estimated build time with assumptions and risks.

For a solo developer, use explicit ranges such as `1–3 days`, `3–7 days`, `1–2 weeks`, `2–4 weeks`, or `over 1 month`. Estimate frontend, backend, integration, security, deployment, and maintenance separately before producing a total.

Do not accept “easy MVP” as an estimate. A candidate that cannot be tested in a narrow scope may be too broad for this experiment.

## Stage 7 — Evaluate Distribution and the First 100 Users

Require a credible first-user plan, not generic recommendations to “do SEO, post on Reddit, and launch on Product Hunt.”

The plan should identify:

- Specific user communities or channels.
- The user's existing behavior in those channels.
- Exact searches, questions, or workflow moments that reveal intent.
- A credible way to reach those users without spam.
- The first distribution experiment.
- The smallest measurable outcome.
- The estimated time and cost of the experiment.
- Risks, channel rules, and reasons the channel might fail.

For SEO-oriented tools, distinguish:

- Informational intent: users want to understand a topic.
- Utility intent: users want to complete a task with a tool.
- Transactional or commercial intent: users are comparing or ready to pay.

Search volume, CPC, keyword difficulty, and expected traffic must be data-backed when a source is available. Otherwise record them as `unknown`; do not invent numbers.

## Stage 8 — Evaluate Monetization

Evaluate the chosen model separately instead of treating every candidate as a generic SaaS.

Possible models include:

- AdSense or other display advertising.
- Freemium.
- Subscription.
- One-time payment.
- Usage-based API pricing.
- Open-source plus hosted service.
- Team or enterprise plan.
- Lead generation or affiliate revenue, where appropriate and compliant.

For **AdSense**, assess the actual prerequisites:

- Is there meaningful recurring search demand?
- Can the tool attract users without continuous expensive promotion?
- Is usage repeatable or mostly one-time?
- Could useful supporting pages earn search traffic without becoming thin or duplicated content?
- Is the likely traffic scale sufficient for the model?
- Are there relevant search-volume and advertising-value data, and how reliable are they?

Do not label something “AdSense potential 8/10” unless the score is based on declared variables and evidence. If traffic and advertising data are missing, report the uncertainty and keep the rating provisional.

For paid SaaS, look for explicit willingness-to-pay signals, costly existing alternatives, team workflows, budgets, or a sufficiently expensive problem. Do not infer willingness to pay from pain alone.

## Stage 9 — Estimate Buildability and Maintenance

Estimate the work across separate dimensions:

- Frontend and UX.
- Backend and data model.
- External APIs and integrations.
- Authentication and authorization.
- Security and privacy.
- Deployment and operational reliability.
- Testing and evaluation.
- Ongoing maintenance and support.
- Dependency on third-party policies or API pricing.

Record the assumptions behind the estimate and confidence in each one. A low initial build estimate does not imply low long-term maintenance.

## Stage 10 — Deterministic Scoring and Decision

The LLM should extract facts, propose classifications, and explain trade-offs. Application code should calculate the final score from stored variables.

The scoring system should:

- Use explicit variable definitions and bounded scales.
- Preserve every component score and its source.
- Penalize unsupported claims and missing evidence.
- Avoid treating LLM self-reported confidence as calibrated probability.
- Apply hard rejection gates before sorting.
- Keep `problem strength` separate from `opportunity strength`.
- Return `rank`, `hold`, or `reject`, rather than forcing every candidate into a ranking.

A possible conceptual formula is:

```text
Opportunity Score =
    Problem Strength
  × Evidence Confidence
  × Wedge Strength
  × Distribution Potential
  × Monetization Potential
  × Buildability
  × (1 - Competition Risk)
  × (1 - Commoditization Risk)
```

This multiplicative form makes weak fundamentals consequential, but its scales, normalization, weights, and thresholds must be calibrated using observed outcomes. It is a starting hypothesis, not a validated formula. Store the component metrics so the score can be changed or recalculated without rerunning every model call.

---

## 7. Suggested Scoring Dimensions

| Dimension | What it measures | Evidence or basis required |
|---|---|---|
| Problem strength | Severity and consequence of the problem | Direct complaints, failed workflows, costly workarounds |
| Independent evidence | Support from independent users and source groups | Deduplicated evidence records and source diversity |
| Recency | Whether the problem remains current | Publication and retrieval dates |
| Frequency | How often the target user faces the problem | User statements, workflow context, usage data where available |
| Workaround strength | Whether users invest effort to solve it today | Scripts, manual steps, paid tools, repeated requests |
| Solution fit | How directly the proposed solution addresses the problem | Explicit mapping from pain point to MVP behavior |
| Competition risk | Strength and coverage of existing alternatives | Competitor feature and pricing records |
| Wedge strength | Evidence-backed difference for a specific segment | Demonstrated gap plus user evidence |
| Commoditization risk | Ease of copying or bundling the feature | Native features, generic tools, AI capabilities, competitor patterns |
| Distribution potential | Access to users and identifiable demand channels | Search data, communities, channel fit, experiment results |
| Monetization potential | Plausible revenue from the specific audience | Willingness-to-pay signals, comparable pricing, ad data if applicable |
| Buildability | Time and technical effort to test the wedge | Task-level effort estimates and integration risks |
| Maintenance risk | Expected cost of operating the product | Dependencies, APIs, support, security, changing platforms |

The table defines the dimensions, not final weights. Weights and scales should be explicit in code/configuration and versioned. Avoid pretending that a subjective 0–10 score is precise evidence.

### Hard rejection or hold gates

Examples of rules to implement and tune:

- **Evidence mismatch:** relevant evidence does not support the central claim → `hold` or `reject`.
- **Insufficient problem evidence:** the problem is based mostly on inference rather than user signals → `hold`.
- **No differentiation:** a strong existing free or bundled alternative covers nearly all of the core workflow, with no evidence-backed gap → `reject`.
- **No accessible audience:** no credible first-user channel or acquisition experiment can be identified → `hold` or `reject`.
- **Unsubstantiated monetization:** financial assumptions depend on invented search, CPC, conversion, or willingness-to-pay numbers → remove those claims and mark the model provisional.
- **MVP too large:** the core wedge cannot be tested within the chosen time budget → narrow the MVP or reject it for the current experiment.
- **Unresolved critical risk:** security, platform access, or third-party dependency makes the core workflow uncertain → `hold` until tested.

Thresholds should be configurable, versioned, and validated. These are starting examples, not universal truths.

---

## 8. Prompt Design: One Role per Stage

Avoid one giant prompt that asks a single model to discover the problem, invent a solution, research competition, defend the idea, estimate the business, and assign a score. Those objectives conflict and make it difficult to identify where the reasoning failed.

Use small, task-specific prompts with constrained JSON outputs. Validate the returned JSON against schemas and reject malformed or unsupported outputs.

### Prompt A — Problem Validator

```text
Role: Evidence-focused problem analyst.

Task:
Evaluate the supplied problem using only the attached evidence records. Do not invent users, pain, frequency, willingness to pay, market size, competitors, or solutions.

Return:
- problem_statement
- target_user
- user_job
- concrete_pain_points
- evidence_for (each item must reference evidence IDs)
- evidence_against (each item must reference evidence IDs)
- evidence_independence_notes
- frequency: observed | inferred | unknown
- workaround_signals
- critical_unknowns
- status: validated | weak | needs_evidence | rejected
- reasons

Rules:
1. Distinguish direct evidence from inference.
2. If the evidence does not support a claim, return unknown.
3. Do not recommend a product yet.
4. Explain what evidence would change your conclusion.
5. Return valid JSON matching the requested schema; no prose outside JSON.
```

### Prompt B — Solution Generator

```text
Role: Product hypothesis generator.

Task:
Generate 3–5 meaningfully different ways to solve the validated problem. Treat the supplied problem as a hypothesis with the stated evidence limitations.

For each solution return:
- solution_name
- target_segment
- triggering_context
- user_job
- workflow
- input_and_output
- workaround_replaced
- likely_advantage
- required_capabilities
- third_party_dependencies
- monetization_hypothesis
- likely_competitor_search_terms
- major_assumptions
- likely_failure_modes

Rules:
1. Explore different product forms, not cosmetic feature variations.
2. Do not claim a solution is novel or underserved; that requires research.
3. Do not fabricate competitor facts, user quotes, search metrics, or pricing.
4. Separate assumptions from facts.
5. Prefer solutions that can be tested with a narrow workflow.
6. Return valid JSON only.
```

### Prompt C — Competition Research Analyst

```text
Role: Competitive intelligence researcher.

Task:
Investigate the supplied solution hypothesis against direct competitors, open-source projects, free utilities, native platform features, general-purpose alternatives, and manual workarounds.
Use the available search tools and attach source URLs to factual claims.

For each alternative return:
- name
- url
- alternative_type
- target_user
- supported_workflow
- feature_overlap: low | medium | high | unknown
- pricing_status: free | paid | open_source | bundled | unknown
- verified_pricing_and_date (when available)
- strengths
- limitations
- evidence_ids
- confidence_basis

Then return:
- competitor_coverage_gaps
- search_queries_used
- likely_saturation
- strongest_existing_substitute
- what_remains_unverified

Rules:
1. Never equate “not found” with “does not exist.”
2. Search multiple phrasings and categories of alternative.
3. Do not invent pricing, traffic, adoption, or feature claims.
4. If a result is uncertain, label it unknown.
5. Keep each claim tied to a URL or evidence ID.
6. Return valid JSON only.
```

### Prompt D — Hostile Critic

```text
Role: Independent, skeptical product reviewer.

Task:
Try to disprove the viability of this solution. Do not improve the pitch or protect the idea. Use the supplied problem evidence and competitor research; cite evidence IDs for factual claims.

Evaluate:
- existing substitutes and overlap
- whether the problem is frequent and costly enough
- differentiation and incumbent response
- adoption and workflow-switching friction
- monetization assumptions
- distribution difficulty
- implementation and maintenance risks
- platform, privacy, security, or policy risks
- commoditization risk

Return:
- strongest_reasons_to_reject
- unsupported_assumptions
- evidence_that_contradicts_the_candidate
- likely_failure_modes
- cheapest_test_to_disprove_the_idea
- additional_research_needed
- verdict: survives | survives_with_conditions | needs_evidence | reject

Rules:
1. Do not invent facts.
2. Do not produce generic objections without explaining their relevance.
3. Treat missing data as uncertainty, not as positive evidence.
4. Do not generate a replacement idea.
5. Return valid JSON only.
```

### Prompt E — Wedge Finder

```text
Role: Product positioning analyst.

Task:
Given the problem evidence, competitor research, and hostile critique, decide whether a defensible narrow wedge exists.

Return:
- target_segment
- specific_job
- context
- existing_alternative_failure
- evidence_for_the_gap (evidence IDs required)
- proposed_differentiation
- why_this_is_not_just_a_feature_label
- reason_an_incumbent_might_not_solve_it (mark as hypothesis if unverified)
- wedge_confidence_basis
- critical_unknowns
- verdict: credible_wedge | possible_but_unproven | no_wedge

Rules:
1. Do not use “AI-powered,” “simpler,” or “better UX” alone as differentiation.
2. If existing alternatives already cover the need, say so.
3. A wedge must be specific to a user, job, and context.
4. Every asserted competitor limitation requires evidence or an explicit unknown label.
5. Return valid JSON only.
```

### Prompt F — MVP Designer

```text
Role: Lean product engineer.

Task:
Design the smallest implementation that can test the accepted wedge. Do not expand the product into a full platform.

Return:
- hypothesis_to_test
- primary_user
- trigger
- core_workflow
- inputs
- outputs
- minimum_features
- explicit_non_features
- acceptance_criteria
- success_metric
- prebuild_validation_experiment
- frontend_estimate
- backend_estimate
- integration_estimate
- security_and_testing_estimate
- deployment_estimate
- maintenance_risks
- total_estimate_range
- assumptions

Rules:
1. Estimate by work category before giving the total.
2. Explain uncertainty and integration risks.
3. Do not add a feature unless it is necessary to test the wedge.
4. Distinguish an MVP from a prototype that cannot validate user value.
5. Return valid JSON only.
```

### Prompt G — Distribution and Monetization Evaluator

```text
Role: Go-to-market skeptic for a solo-built micro-product.

Task:
Assess how this specific product could reach its first 100 relevant users and whether its proposed monetization model is plausible. Use available evidence and clearly mark unknowns.

Return:
- target_user_profile
- top_distribution_channels
- channel_specific_reasoning
- exact_search_or_community_intents
- first_experiment
- experiment_cost_and_time
- success_threshold
- first_100_users_path
- usage_frequency: daily | weekly | monthly | occasional | one_time | unknown
- search_intent: informational | utility | transactional | mixed | unknown
- monetization_model
- willingness_to_pay_evidence
- required_search_or_ad_data
- key_economic_unknowns
- verdict: plausible | conditional | weak | unknown

Rules:
1. “Use SEO, Reddit, and Product Hunt” is not a sufficient plan.
2. Never invent search volume, CPC, conversion rates, revenue, or willingness to pay.
3. For AdSense, distinguish search-demand evidence from assumptions about page monetization.
4. Provide a test that can falsify the distribution hypothesis.
5. Return valid JSON only.
```

### Prompt H — Final Evidence Auditor

```text
Role: Evidence and consistency auditor.

Task:
Audit the complete opportunity dossier before scoring. Do not improve its narrative. Find unsupported statements, mismatched evidence, contradictions, stale data, and numerical claims without a source.

Return:
- unsupported_claims
- irrelevant_or_mismatched_evidence
- duplicate_or_non_independent_evidence
- stale_or_missing_dates
- unsupported_numerical_claims
- contradictory_findings
- schema_or_consistency_errors
- required_repairs
- status: pass | fail | needs_more_evidence

Rules:
1. Reference claim IDs, evidence IDs, and URLs wherever possible.
2. Do not repair facts by guessing.
3. Failure to verify is not proof that a claim is false, but it must be marked unverified.
4. Return valid JSON only.
```

---

## 9. Model Strategy and Orchestration

Use models according to task complexity and cost, not because every stage needs the most expensive model.

A reasonable starting policy:

- **Low-cost model:** classify records, extract fields, deduplicate obvious patterns, normalize schemas.
- **Stronger reasoning model:** generate diverse solution hypotheses, assess trade-offs, synthesize evidence, and design a wedge/MVP.
- **Independent critic model or separate call:** attempt to falsify a candidate rather than repeat the generator's reasoning.
- **Search and deterministic code:** verify external claims, fetch source metadata, deduplicate evidence, validate schemas, calculate metrics, and apply decision gates.

Do not assume that using different model names automatically creates independence. Distinct prompts, separate context windows, adversarial evaluation, traceable sources, and deterministic validation matter as well.

### Cost controls

- Apply problem-validation gates before deep competitor research.
- Cache search results and source extracts with retrieval timestamps.
- Reuse verified competitor records across candidates when still current, but re-check time-sensitive fields such as pricing.
- Use structured, limited outputs rather than long free-form reports.
- Retry only failed stages rather than regenerating the whole report.
- Record model, prompt version, token use, tool calls, latency, and errors per stage.
- Keep prompt and score versions so outputs can be compared across pipeline iterations.

---

## 10. Recommended State Machine

```text
problem_discovered
    -> problem_validation_pending
    -> problem_validated | problem_needs_evidence | problem_rejected

problem_validated
    -> solution_generation_pending
    -> solutions_generated

solutions_generated
    -> competitor_research_pending
    -> solutions_researched

solutions_researched
    -> critique_pending
    -> survives | survives_with_conditions | needs_evidence | rejected

survives
    -> wedge_analysis_pending
    -> credible_wedge | possible_but_unproven | no_wedge

credible_wedge
    -> mvp_design_pending
    -> mvp_defined

mvp_defined
    -> distribution_and_monetization_pending
    -> business_hypothesis_defined

business_hypothesis_defined
    -> evidence_audit_pending
    -> evidence_audit_passed | evidence_audit_failed

evidence_audit_passed
    -> score_calculation_pending
    -> ranked | hold_for_evidence | rejected
```

Every transition should save the stage input, stage output, prompt version, model identifier, evidence references, validation results, and timestamp. A failed stage should be retried or repaired locally without erasing its earlier output.

---

## 11. Storage and Auditability

Persist intermediate artifacts rather than storing only the final Markdown report.

Suggested entities/tables:

- `problems`
- `evidence_records`
- `problem_evidence_links`
- `solution_candidates`
- `competitors`
- `competitor_evidence_links`
- `critiques`
- `wedge_assessments`
- `mvp_specs`
- `distribution_assessments`
- `monetization_assessments`
- `build_estimates`
- `score_runs`
- `pipeline_runs`
- `prompt_versions`

Important design requirements:

- Many-to-many links between problems, evidence, solutions, and competitors.
- Versioned scoring configurations and prompts.
- Immutable records of prior stage outputs for auditability.
- Status transitions and failure reasons.
- Clear distinction between sourced facts, model interpretations, and assumptions.
- Score breakdowns that can be recalculated without rerunning research.

---

## 12. Evaluation Plan for the New Pipeline

Do not judge the redesigned pipeline only by how persuasive its reports look. Evaluate whether its outputs are more relevant, grounded, and useful for decisions.

### Build a small labeled test set

Start with a set of previously generated problems and opportunities, including known failures. Label examples for:

- Problem evidence relevance.
- Evidence independence.
- Competitor coverage.
- Accuracy of feature-overlap claims.
- Whether the proposed wedge is genuinely distinct.
- MVP scope realism.
- Build-time estimate quality.
- Distribution specificity.
- Monetization claim support.
- Correct rejection of weak ideas.

### Track pipeline metrics

- Percentage of claims with valid evidence links.
- Percentage of evidence links judged relevant to the attached claim.
- Duplicate/independent-source detection accuracy.
- Unsupported numerical-claim rate.
- Competitor recall on the labeled set.
- False-positive rate for “credible wedge.”
- Percentage of MVPs that meet the chosen build-time budget.
- Percentage of candidates correctly held or rejected.
- Cost and latency per accepted opportunity.
- Later, observed validation outcomes: interviews, sign-ups, repeat usage, conversions, and retention.

Run the old and new pipelines against the same input set. Compare stage artifacts—not merely final scores. This will reveal whether the improvement comes from better research, better wedge selection, better MVP scoping, or better scoring.

---

## 13. Implementation Order

Implement the redesign in this order to avoid building every agent before proving that the changes help.

### Phase 1 — Fix trustworthiness first

1. Add the structured evidence record and problem-to-evidence links.
2. Add claim/evidence relevance checks and duplicate-source grouping.
3. Remove unsupported confidence, AdSense, and market claims from the current report—or clearly label them provisional.
4. Version prompts and persist intermediate outputs.

### Phase 2 — Improve solution quality

5. Add multi-solution generation for each validated problem.
6. Add competitor research covering free, open-source, native, and manual alternatives.
7. Add the hostile critic.
8. Add wedge analysis with a genuine “no wedge” outcome.

### Phase 3 — Improve execution feasibility

9. Generate MVP specs only for candidates with credible wedges.
10. Add a first-100-users distribution experiment.
11. Add separate monetization and buildability assessments.

### Phase 4 — Make ranking auditable

12. Compute scores in code from explicit variables.
13. Add configurable kill gates and statuses: `rank`, `hold`, and `reject`.
14. Evaluate against a labeled set and version the scoring configuration.
15. Track real validation outcomes to recalibrate weights and thresholds over time.

---

## 14. Core Rules

1. **A real problem is not automatically a viable opportunity.**
2. **Generate multiple solution hypotheses; do not marry the first idea.**
3. **Research competitors before claiming a gap.** Include open-source, free, native, and manual alternatives.
4. **Use an independent hostile critic.** The creator of a proposal should not be its only evaluator.
5. **A wedge must be specific and evidence-backed.** Generic AI claims are not differentiation.
6. **Design the MVP to test the wedge.** Keep non-features explicit.
7. **Treat distribution as a product requirement.** A buildable product with no accessible audience is not a credible opportunity.
8. **Do not fabricate search or revenue metrics.** Unknown is a valid result.
9. **LLMs do not assign the final authoritative score.** Code calculates scores from transparent variables.
10. **Keep the option to reject.** The system's job is to identify credible opportunities, not to make every idea look viable.
11. **Save intermediate artifacts.** The system must explain why a candidate advanced, stalled, or was rejected.
12. **Validate the pipeline experimentally.** Compare its claims against labeled examples and later real-world outcomes.

---

## 15. Definition of Done

The redesigned layer is ready for an experimental run when:

- Each validated problem can produce multiple distinct solution candidates.
- Every competitor claim has a traceable source or is explicitly marked unknown.
- Evidence-to-claim relevance is checked, not assumed.
- Each candidate is independently critiqued.
- Candidates can be rejected for having no meaningful wedge.
- MVP scope includes non-features, acceptance criteria, and a testable success metric.
- Distribution includes a concrete first experiment rather than generic channel suggestions.
- Monetization and AdSense assumptions are separated from verified data.
- Build estimates show assumptions and work categories.
- Scores are calculated deterministically and have a visible component breakdown.
- The pipeline can return `hold` or `reject` instead of fabricating certainty.
- Prompt versions, model calls, evidence, and stage outputs are preserved for evaluation.

The immediate objective is not to produce a longer opportunity report. It is to produce **fewer, better-supported candidates that survive serious scrutiny**.
