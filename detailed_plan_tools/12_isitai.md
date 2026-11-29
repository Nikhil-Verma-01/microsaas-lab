# VISION.md: IsItAI.tools

> **Tagline:** Free Instant In-Browser AI Content Authenticity & Sentence Burstiness Inspector  
> **Target Audience:** Content marketers, freelance copywriters, editors, educators, publishers, SEO agencies  
> **Status:** Stage 1 Product Specification & Architecture Blueprint  
> **Repository Role:** Single Source of Truth (`VISION.md`) for Solo Developer Execution

---

## 1. Executive Summary & Core Philosophy

**IsItAI.tools** provides an indispensable utility for the post-ChatGPT internet: **a transparent, unmetered, and free web tool to inspect whether text was AI-generated, human-written, or mechanically rewritten.**

As generative AI floods the web with synthetic articles, editors and website owners live in constant fear of Google algorithm penalties and unoriginal copy. However, existing commercial AI detectors (Originality.ai, Copyleaks, Winston) lock every check behind aggressive paywalls, require credit cards, and operate as opaque "black boxes" that return arbitrary percentages without explanation.

IsItAI.tools wins on **transparency and friction-free accessibility**:
1. **Explainable Linguistic Metrics:** Instead of a mysterious "84% AI" black box, it visualizes the two true mathematical markers of synthetic text: **Perplexity** (predictability of word choice) and **Burstiness** (variation in sentence length and rhythm).
2. **Interactive Sentence Heatmap:** Highlights sentences in color-coded layers: green for varied human cadence, red for uniform algorithmic patterns.
3. **High-Volume Passive Revenue Engine:** Leverages immense global search intent (`free ai detector online`) to generate passive income through AdSense display networks and high-converting writing tool affiliate partnerships.

---

## 2. Problem Statement & Real-World Validation

### The Core Friction
Writers, editors, and SEO managers need to check articles daily. Having to pay $15 to $30 a month or buy individual credits just to verify a 500-word draft is prohibitive for freelancers, small bloggers, and students.

### Empirical Evidence & Grounded Demand
Marketers and writers continuously seek a reliable, unmetered alternative:
> *"How to check AI written content? Can anyone suggest free genuine tools? Originality and Copyleaks charge a fortune per word, and the free detectors are full of broken ads and malware. Is there an honest, free tool to check if text is written by ChatGPT?"*  
> **Source:** Reddit `r/Blogging` & `r/SEO` (Evidence ID: `web:07e85c2cbfb9ef6d`)

### Why Existing Alternatives Fail
- **Originality.ai / Copyleaks:** Expensive credit-based subscription models targeting enterprise agencies; zero free tier for everyday bloggers.
- **Spam Free Detectors:** Riddled with aggressive popups, fake loading timers, and inaccurate random number generators that flag 100% human texts as AI.
- **Lack of Explainability:** They give a flat percentage score without teaching the writer *which* specific sentences sound robotic or why.

---

## 3. The Unfair Advantage & Differentiated Wedge

### The Differentiated Wedge
**Explainable Linguistic Breakdown & 100% Free Unmetered Checks.**
IsItAI.tools breaks down the text visually so writers can fix robotic phrasing immediately:
- **Sentence Burstiness Meter:** Human writing naturally mixes 4-word punchy sentences with 25-word complex clauses. AI writes in monotonous 12-to-16-word structures.
- **Vocabulary Perplexity:** Flags predictable n-gram pairings common to LLM training sets.
- **Inline Fix Suggestions:** Suggests humanizing rhythm tweaks with 1 click.

```text
[ Commercial Detectors (Originality/Copyleaks) ]  [ IsItAI.tools ]
  * $20+/month mandatory subscription               * 100% Free & unmetered in browser
  * Opaque single percentage score                  * Visual Perplexity & Burstiness heatmap
  * Word limit paywalls                             * Instant check up to 5,000 words per paste
  * No guidance on how to fix writing               * Actionable sentence rhythm humanizer tips
```

---

## 4. End-to-End User Experience & Wireframe Flow

### The 4-Step User Journey
1. **Paste Content:**
   - User pastes up to 5,000 words of text into the clean, centered editor box (or pastes a live URL to scrape).
2. **Instant Linguistic Analysis (500ms):**
   - In half a second, the client-side/edge algorithm evaluates n-gram frequencies, variance of sentence length, and vocabulary entropy.
3. **Interactive Results Heatmap:**
   - **Overall Authenticity Score:** e.g., *"91% Likely Human Written"*.
   - **Burstiness Gauge:** Visualizing sentence length variation over the entire text.
   - **Sentence-by-Sentence Breakdown:**
     - 🟢 *Human Cadence:* Varied syntax and authentic rhythm.
     - 🟡 *Borderline Structure:* Predictable phrasing.
     - 🔴 *Robotic Signature:* Monotonous clause structure and generic transitional phrases (*"Furthermore", "In summary", "Crucial"*).
4. **Export & Humanize:**
   - 1-Click *"Copy Authenticity Badge"* to include in client deliverables, or export a branded PDF Audit Certificate.

---

## 5. Technical Architecture & Tech Stack

### Recommended Stack
- **Frontend Framework:** Next.js (App Router) + TailwindCSS.
- **Linguistic Engine:**
  - Lightweight client-side / edge statistical evaluator: calculates Shannon entropy, n-gram probability matrices, and sentence variance via WebAssembly or Fast API.
  - Secondary Groq API (`qwen/qwen3.8-27b`) validator for deeper semantic nuance checks.
- **URL Scraper:** Scrapling Fetcher running on edge functions to pull clean article text from any live URL.
- **Monetization Engine:** Google AdSense responsive units + Impact/ShareASale affiliate tracking.
- **Hosting:** Vercel / Cloudflare Pages.

### Architectural Diagram
```mermaid
flowchart TD
    Input["User Pastes Text or Enters Article URL"] --> Engine["Statistical Linguistic Evaluator"]
    Engine --> Metrics["Perplexity & Burstiness Calculation"]
    Metrics --> Heatmap["Interactive Color-Coded Sentence Heatmap"]
    Heatmap --> Badge["Copyable Authenticity Verification Badge"]
    Heatmap --> Certificate["PDF Audit Certificate (Pro / $6/mo)"]
    Heatmap -.-> AdSense["High-Impression AdSense Banners"]
    Heatmap -.-> Affiliates["Affiliate Links (Grammarly, Jasper, Surfer)"]
```

---

## 6. Two-Week Solo MVP Implementation Roadmap

- **Days 1–3: Text Scoring Algorithm & Statistical Heuristics**  
  Implement client-side perplexity and sentence length burstiness algorithms. Test against known datasets of GPT-4, Claude, and human essays.

- **Days 4–7: Interactive Heatmap UI**  
  Build the rich-text reader that splits text into sentences and applies dynamic color highlighting with hover explanations.

- **Days 8–10: URL Scraper & PDF Certificate Builder**  
  Add URL input mode to inspect live blog posts. Build printable PDF verification certificate with timestamp and verification ID.

- **Days 11–14: AdSense Placements, Affiliate Integration & SEO Pages**  
  Add AdSense ad units and affiliate recommendation cards. Programmatically generate 20 comparison landing pages (`/chatgpt-detector`, `/claude-detector`, etc.). Deploy to production.

---

## 7. SEO, Distribution & Organic Growth Playbook

### High-Intent Search Keywords
- `free ai content detector online`
- `check if article is ai written free`
- `free ai text checker no login`
- `best free alternative to originality ai`
- `sentence burstiness checker online`

### Organic Content Marketing Strategy
- Programmatic landing pages targeting specific AI models:
  - `isitai.tools/check-gpt-4o`
  - `isitai.tools/check-claude-3-opus`
  - `isitai.tools/detect-deepseek-writing`
- Educational articles targeting content creators:
  - *"What is Sentence Burstiness and Why Does Google Value It?"*
  - *"How to Humanize AI Content Without Shady Spinning Software"*

### Community Launch Playbook
- **Reddit (`r/Blogging`, `r/SEO`, `r/freelanceWriters`):** Launch as a community utility: *"I got sick of paying $20/mo for Originality.ai just to check short blog posts, so I built an explainable, 100% free detector that shows you sentence burstiness."*
- **Twitter / X:** Post viral comparisons analyzing famous viral threads and corporate press releases.

---

## 8. Monetization Blueprint & Passive Income Model

### Monetization Channels
1. **AdSense & Programmatic Display Advertising (10/10 SEO Potential):**
   - AI detector search queries have enormous global monthly search volume (over 1.5M searches/month across variations).
   - High page RPMs (**$15–$30**) on marketing, writing, and education categories.
2. **High-Converting Affiliate Partnerships:**
   - Recommend grammar tools (Grammarly, ProWritingAid) and SEO software (SurferSEO) yielding **$20–$50 per referral**.
3. **Pro Tier ($6/month):**
   - Bulk multi-URL scanning, API access for developers, and white-label client PDF audit certificates.

### Projected Passive Revenue Milestones
- **30,000 monthly visitors (AdSense + Affiliates):** **$1,100/month**
- **150,000 monthly visitors:** **$5,500/month**
- **500,000 monthly visitors:** **$18,500/month**

---

## 9. Long-Term Evolution & Post-Launch Horizons

- **V2: Chrome Extension:** Check any highlighted text on any webpage or Google Doc with 1 right-click.
- **V3: CMS Plugin (WordPress / Ghost):** Automatically audit articles in the WordPress block editor before hitting publish.
- **V4: Developer REST API:** Low-cost API endpoint for agency pipelines to batch-audit 10,000 articles.

---

## 10. Developer Execution Checklist

- [ ] Build responsive Next.js frontend with large textarea and character counter.
- [ ] Implement statistical sentence burstiness and n-gram perplexity algorithms.
- [ ] Create color-coded sentence highlighting engine with tooltip explanations.
- [ ] Implement URL content scraper for live article audits.
- [ ] Place 2 high-viewability AdSense units (top banner and sticky sidebar).
- [ ] Add affiliate recommendation card (*"Humanize your tone with Grammarly"*).
- [ ] Deploy to Vercel and verify Core Web Vitals score is 98+.
