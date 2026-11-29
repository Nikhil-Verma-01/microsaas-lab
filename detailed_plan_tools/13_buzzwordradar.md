# VISION.md: BuzzWordRadar

> **Tagline:** Real-Time Emerging Neologisms, Slang Spikes & Zero-Volume Keyword Velocity Tracker  
> **Target Audience:** SEO strategists, content marketers, copywriters, social media managers, journalists  
> **Status:** Stage 1 Product Specification & Architecture Blueprint  
> **Repository Role:** Single Source of Truth (`VISION.md`) for Solo Developer Execution

---

## 1. Executive Summary & Core Philosophy

**BuzzWordRadar** solves the biggest blind spot in digital marketing: **ranking for viral keywords and cultural neologisms before SEO giants like Ahrefs or SEMrush even know they exist.**

Every month, internet culture coins new terms—from tech terminology (*"vibe coding"*, *"agentic AI"*, *"cybertruck"*) to cultural and consumer slang (*"demure"*, *"doom spending"*, *"micro-dosing"*). Creators who rank on page 1 for these terms during the initial spike capture massive organic traffic with near-zero keyword competition.

However, traditional keyword tools rely on monthly Google search clickstream feeds that lag by 30 to 90 days, labeling these exploding trends as "0 Search Volume".

BuzzWordRadar provides **real-time cultural velocity tracking**:
1. **Community Scraping Pipeline:** Continuously monitors Reddit, TikTok hashtags, Substack, and Twitter for terms experiencing a >500% week-over-week frequency surge.
2. **Intent & Context Classification:** Explains the origin, definition, phonetic pronunciation, and commercial search intent of each emerging term.
3. **The "Zero-Volume Goldmine":** Alerts marketers to newly coined terms with low difficulty scores, allowing them to publish articles before anyone else.

---

## 2. Problem Statement & Real-World Validation

### The Core Friction
By the time an emerging buzzword shows up on SEMrush or Google Trends, thousands of competitors have already written articles. The most profitable window for ranking is the 3-week window between a word's coining and its mainstream indexing.

### Empirical Evidence & Grounded Demand
Marketers and researchers repeatedly articulate this need:
> *"Is there a tool to discover newly created words such as 'Cybertruck' or emerging cultural slang? By the time Ahrefs or Google Trends shows search volume, the trend is already peaked. We need a way to identify newly coined words for SEO and content creation right when they start bubbling up."*  
> **Source:** Reddit `r/SEO` & `r/marketing` (Evidence ID: `web:2d2a45a19131a980`)

### Why Existing Alternatives Fail
- **Ahrefs / SEMrush:** Extremely slow database updates. They update search volume on 30-to-60-day cycles and filter out new terms as "low-volume noise".
- **Google Trends:** Great for checking a term you *already* know about, but offers no discovery feed or ranked leaderboard for newly born words.
- **Urban Dictionary:** Riddled with inappropriate user submissions, no statistical velocity tracking, and no SEO intent metrics.

---

## 3. The Unfair Advantage & Differentiated Wedge

### The Differentiated Wedge
**Early-Stage Social Velocity Indexing & Automated SEO Intent Mapping.**
BuzzWordRadar continuously computes a **"Neologism Velocity Score (NVS)"**:
$$\text{NVS} = \frac{\text{Mentions this week}}{\text{Mentions previous 4-week baseline}} \times \text{Cross-Platform Dispersion}$$
If a term spikes across Reddit, TikTok, and Twitter simultaneously, it is immediately indexed with its definition, search intent classification, and content angle recommendations.

```text
[ Traditional SEO Tools (Ahrefs) ]           [ BuzzWordRadar ]
  * 30-90 day database refresh lag              * Real-time 24-hour social velocity alerts
  * Labels newly coined terms as "0 volume"     * Surfaces terms before Google indexes them
  * Purely historical search volume             * Predictive cultural momentum scoring
  * No cultural context or slang definition     * Definition, origin story, and content angles
```

---

## 4. End-to-End User Experience & Wireframe Flow

### The 4-Step User Journey
1. **Daily Emerging Words Leaderboard:**
   - User visits `buzzwordradar.com` and views today's top 20 emerging neologisms ranked by velocity score.
2. **Word Deep Dive & Cultural Dossier:**
   - Clicking a term (e.g., *"Doom Spending"*) displays:
     - **Definition & Etymology:** What it means and where it originated.
     - **7-Day Velocity Curve:** Visual sparkline showing platform mentions.
     - **Sample Quotes:** Direct quotes from Reddit and Twitter discussions illustrating how real humans use the term.
     - **Commercial Potential:** Monetization ideas (affiliate, SaaS, ecommerce, content).
3. **Keyword Angle Generator:**
   - 1-Click suggested blog post titles: *"What is Doom Spending? 5 Signs You're Falling for the Trend"*.
4. **Custom Alerts & Weekly Digest:**
   - Subscribe to email or Slack alerts when words in your specific niche (Tech, Finance, Wellness, Fashion) cross a 500% velocity threshold.

---

## 5. Technical Architecture & Tech Stack

### Recommended Stack
- **Frontend Framework:** Next.js (App Router) + TailwindCSS.
- **Data Ingestion Engine:** Python / Scrapling scraping Reddit popular feeds, Hacker News, Substack, and TikTok hashtag counters on a daily scheduled cron.
- **NLP & Filtering Engine:** spaCy / NLTK for entity recognition and n-gram frequency extraction; Groq Cloud (`qwen/qwen3.8-27b`) for auto-generating clear dictionary definitions and intent summaries.
- **Database:** Supabase (PostgreSQL) storing words, timestamps, frequency counts, and velocity metrics.
- **Hosting:** Vercel (Frontend) + GitHub Actions / Modal (Daily batch collector).

### Architectural Diagram
```mermaid
flowchart TD
    Scraper["Scrapling Community Collector (Reddit/TikTok/X)"] --> Ngram["N-Gram Frequency & Velocity Calculator"]
    Ngram --> Filter["Novelty Filter (Excludes Known Dictionary Words)"]
    Filter --> Groq["Groq LLM Definition & Intent Classifier"]
    Groq --> DB["Supabase Neologisms Database"]
    DB --> Web["Public Daily Leaderboard (AdSense)"]
    DB --> Alert["Weekly Pro Alert Email ($9/mo)"]
    Alert -.-> Stripe["Stripe Billing Engine"]
```

---

## 6. Two-Week Solo MVP Implementation Roadmap

- **Days 1–3: Scraping & N-Gram Delta Engine**  
  Set up Scrapling worker collecting top posts from 15 high-volume subreddits and social feeds. Build frequency comparison script measuring week-over-week deltas.

- **Days 4–7: LLM Definition & Categorization Pipeline**  
  Filter out standard English words (using dictionary whitelist). Send spiking novel terms to Groq LLM to generate dictionary-style definition, phonetic pronunciation, and sample usages.

- **Days 8–10: Frontend Leaderboard & Word Detail Pages**  
  Build clean directory UI with search bar, category filters (Tech, Culture, Finance), and sparkline trend charts.

- **Days 11–14: Programmatic SEO, Newsletter & Launch**  
  Generate static programmatic pages for each word (`/word/doom-spending`). Setup Resend email alerts and Stripe subscription ($9/mo Pro). Launch on Product Hunt and Twitter.

---

## 7. SEO, Distribution & Organic Growth Playbook

### High-Intent Search Keywords
- `tool to discover newly created words`
- `trending slang tracker for marketers`
- `emerging search terms tracker 2026`
- `new words added to english language tracker`
- `zero volume keyword discovery tool`

### Organic Programmatic SEO Strategy
- Every newly tracked word automatically generates a permanent, high-ranking dictionary page:
  - `buzzwordradar.com/word/vibe-coding`
  - `buzzwordradar.com/word/doom-spending`
  - `buzzwordradar.com/word/brain-rot`
- Because BuzzWordRadar publishes these definitions weeks before Merriam-Webster or Wikipedia, it captures the **Featured Snippet (Position #1)** on Google.

### Community Launch Playbook
- **Reddit (`r/SEO`, `r/copywriting`, `r/socialmedia`):** Share a weekly list: *"5 newly coined words that spiked 800% this week on Reddit with zero keyword competition on Google."*
- **Twitter / X:** Post daily bite-sized word graphics that social media managers love to retweet.

---

## 8. Monetization Blueprint & Passive Income Model

### Monetization Channels
1. **AdSense & Programmatic Advertising:**
   - Massive organic traffic on programmatic word definition pages generates continuous high-volume display ad impressions.
2. **Pro Trend Alerts ($9/month or $80/year):**
   - Weekly exclusive CSV download of top 100 spiking keywords with raw velocity data and suggested article outlines.
3. **Sponsored Trend Placements & Agency API:**
   - Media agencies and marketing teams pay $49/mo for automated webhook access to pipe emerging keywords into their content pipelines.

### Projected Passive Revenue Milestones
- **50 newsletter subscribers + 20k ad visits:** **$850/month**
- **250 newsletter subscribers + 100k ad visits:** **$4,250/month**
- **800 newsletter subscribers + 400k ad visits:** **$15,200/month**

---

## 9. Long-Term Evolution & Post-Launch Horizons

- **V2: Domain Name Matcher:** Automatically cross-reference spiking words with available `.com` and `.ai` domain names for domain investors.
- **V3: E-Commerce Product Trend Predictor:** Detect viral product names before they explode on Amazon and TikTok Shop.
- **V4: Chrome Extension:** Highlight any word on any webpage to see its social velocity and cultural timeline.

---

## 10. Developer Execution Checklist

- [ ] Write Python ingestion script with Scrapling collecting daily social text dumps.
- [ ] Implement English dictionary whitelist filter to isolate novel terms.
- [ ] Connect Groq API to format definitions into structured JSON.
- [ ] Build Next.js directory interface with TailwindCSS.
- [ ] Configure dynamic SSG (Static Site Generation) for programmatic `/word/[slug]` SEO pages.
- [ ] Place AdSense banners and configure Resend weekly newsletter dispatch.
- [ ] Deploy to Vercel and set up automated daily GitHub Actions cron.
