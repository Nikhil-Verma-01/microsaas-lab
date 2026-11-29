# VISION.md: WebinarClipper

> **Tagline:** Long-Form Educational Video & Webinar Soundbite Insight Extractor  
> **Target Audience:** Course creators, webinar hosts, marketing agencies, podcasters, conference organizers  
> **Status:** Stage 1 Product Specification & Architecture Blueprint  
> **Repository Role:** Single Source of Truth (`VISION.md`) for Solo Developer Execution

---

## 1. Executive Summary & Core Philosophy

**WebinarClipper** solves the content repurposing bottleneck for knowledge creators: **turning 60-to-90-minute educational videos into high-signal soundbites, searchable knowledge libraries, and text assets.**

Creators, educators, and B2B marketers sit on dozens of hours of recorded webinars, workshops, and podcasts. However, mining those hours for key takeaways requires either manual re-watching or hiring expensive human video editors.

WebinarClipper automates the extraction of intellectual value:
1. **Pedagogical Density Scoring:** Rather than looking for loud audio spikes or viral TikTok memes (which existing tools prioritize), WebinarClipper evaluates transcripts for conceptual depth, unique framework explanations, actionable advice, and audience Q&A breakthroughs.
2. **Searchable Knowledge Hub:** Automatically tags, categorizes, and timestamps extracted segments into a searchable web library for easy reference and embedding.
3. **High-Ticket Content Repurposing:** Generates ready-to-publish LinkedIn thought-leadership carousels, newsletter excerpts, and timestamped video clip coordinates in under 45 seconds.

---

## 2. Problem Statement & Real-World Validation

### The Core Friction
B2B marketers and educational creators spend thousands of dollars hosting webinars and training sessions. Once the live session concludes, 95% of the valuable knowledge remains locked in an unsearchable 1-hour recording that prospective customers will never watch in full.

### Empirical Evidence & Grounded Demand
Educators and media creators explicitly articulate this operational vacuum:
> *"I have a bunch of videos -- webinars -- from which I would like to extract the most insightful comments and tag them into a library. Is there a tool that can analyze long-form video transcripts, pull out pedagogical insights, and let me organize them easily?"*  
> **Source:** Reddit `r/videography` & `r/content_marketing` (Evidence ID: `web:8c5b36412f1e6267`)

### Why Existing Alternatives Fail
- **Opus Clip / Klap / Munch:** Built strictly for short-form entertainment (TikTok/Reels/Shorts). They aggressively slap auto-captions and emojis over random 30-second clips, completely missing nuanced B2B frameworks, technical explanations, and pedagogical takeaways.
- **Manual Video Editing:** Takes 4–6 hours per webinar to review, set in/out points in Premiere Pro, and export.
- **Otter.ai / Descript:** Excellent for raw transcription and text editing, but lack automated semantic insight ranking and automated cross-webinar knowledge categorization.

---

## 3. The Unfair Advantage & Differentiated Wedge

### The Differentiated Wedge
**Insight-First Semantic Ranking & Structured Knowledge Categorization.** Instead of a generic viral score, WebinarClipper calculates an **"Insight Density Score"** based on:
1. *Framework Definition* (e.g., speaker introduces a named concept or step-by-step model).
2. *Counter-Intuitive Insight* (e.g., speaker challenges conventional wisdom).
3. *Actionable Heuristic* (e.g., specific tactics, numbers, or rules of thumb).

```text
[ Viral Short Makers (Opus/Munch) ]            [ WebinarClipper ]
  * Focuses on emotional volume/hype            * Focuses on pedagogical depth & signal
  * Adds flashing emojis & punchy cuts          * Extracts complete conceptual soundbites
  * 30-second TikTok clips                      * 2-5 min educational clips + text briefs
  * Disconnected single exports                 * Searchable, taggable knowledge base
```

---

## 4. End-to-End User Experience & Wireframe Flow

### The 4-Step User Journey
1. **Input Video Source:**
   - User inputs a YouTube / Vimeo link or uploads an MP4 / M4A file / VTT / SRT transcript.
2. **Semantic Analysis (30s):**
   - The engine processes the transcript, divides it into semantic chapters, and flags high-signal discussion blocks.
3. **Interactive Insight Dashboard:**
   - User receives a prioritized leaderboard of top 5–10 moments:
     - **Moment Title & One-Sentence Takeaway**
     - **Exact Timestamp:** `[14:22 - 17:45]` (with preview player)
     - **Category Tags:** `#PricingStrategy`, `#ClientRetention`, `#Framework`
     - **Repurposed Text Asset:** 1-Click ready LinkedIn carousel copy and newsletter summary.
4. **Export & Embed:**
   - 1-Click download of trimmed MP4 clip, copy embed snippet, or push to Notion / Airtable library.

---

## 5. Technical Architecture & Tech Stack

### Recommended Stack
- **Frontend Framework:** Next.js (App Router) + TailwindCSS + Lucide Icons.
- **Video Player & Processing:** Video.js for web preview; `ffmpeg.wasm` for client-side trimming or cloud-based AWS Lambda / Cloudflare Workers with FFmpeg for server-side clipping.
- **AI Transcription & Extraction:**
  - Whisper API (Groq Whisper or OpenAI Whisper) for timestamped word-level transcripts.
  - Groq Cloud (`qwen/qwen3.8-27b`) for semantic density scoring and structured asset generation.
- **Database:** Supabase (PostgreSQL) for user libraries, tags, and saved clips.
- **Hosting:** Vercel.

### Architectural Diagram
```mermaid
flowchart TD
    Video["Long Video / YouTube Link / VTT"] --> Whisper["Timestamped Whisper Transcription"]
    Whisper --> Chunker["Semantic Chapter Chunking"]
    Chunker --> Groq["Groq LLM Insight Density Scorer"]
    Groq --> Ranking["Ranked Soundbites (2-5 min)"]
    Ranking --> Assets["LinkedIn Carousel + Newsletter Excerpt"]
    Ranking --> FFmpeg["FFmpeg Video Clipper Engine"]
    FFmpeg --> Library["Searchable Tagged Video Library"]
    Library -.-> Stripe["$19/mo Pro Tier (Stripe)"]
```

---

## 6. Two-Week Solo MVP Implementation Roadmap

- **Days 1–3: Video & Transcript Ingestion Pipeline**  
  Implement YouTube URL transcript fetching (via public subtitle endpoints) and direct VTT/SRT upload. Test Whisper integration for uploaded audio files.

- **Days 4–7: Semantic Insight Extraction Engine**  
  Engineer prompts for Groq LLM to identify high-density teaching moments, outputting start/end timestamps, executive summaries, and category tags.

- **Days 8–10: Video Preview & Clip Player UI**  
  Build clean frontend dashboard featuring video player synced with interactive timestamp markers, tag filters, and 1-click clipboard copy for social posts.

- **Days 11–14: FFmpeg Clipping, Stripe Billing & Launch**  
  Add basic video trimming via cloud function or `ffmpeg.wasm`. Setup Stripe billing (1 free webinar analysis/mo, $19/mo Pro). Deploy and launch.

---

## 7. SEO, Distribution & Organic Growth Playbook

### High-Intent Search Keywords
- `extract highlights from webinar transcript`
- `ai tool to find best moments in long video`
- `turn webinar into linkedin posts online`
- `webinar content repurposing tool`
- `educational video soundbite extractor free`

### Organic Content Marketing Strategy
- Publish teardowns and case studies of famous conference talks and podcasts:
  - *"How to Turn a 1-Hour SaaStr Webinar into 12 High-Value LinkedIn Posts"*
  - *"The Step-by-Step Guide to Repurposing Zoom Workshops"*
  - *"Top 5 Tools for Repurposing B2B Video Content in 2026"*

### Community Launch Playbook
- **Reddit (`r/content_marketing`, `r/podcasting`, `r/videography`):** Share a free case study: *"We ran 10 famous Y Combinator startup school lectures through an insight extractor—here is what was identified as the highest-density advice."*
- **Twitter / X & LinkedIn:** Post before/after demonstrations showcasing an unedited 60-minute Zoom recording turning into 5 high-converting LinkedIn carousels.

---

## 8. Monetization Blueprint & Passive Income Model

### Monetization Channels
1. **Freemium Micro-SaaS Subscription:**
   - **Free Plan:** 1 video analysis per month (up to 45 mins), text takeaways and timestamps only.
   - **Pro Tier ($19/month or $180/year):** Unlimited video analyses, direct MP4 video clip downloads, custom tag taxonomy, and Notion library sync.
2. **Agency / Team Plan ($49/month):** 5 user seats, batch YouTube channel importing, and white-label client reports.

### Projected Passive Revenue Milestones
- **25 active paid subscribers:** **$475/month**
- **150 active paid subscribers:** **$2,850/month**
- **500 active paid subscribers:** **$9,500/month**

---

## 9. Long-Term Evolution & Post-Launch Horizons

- **V2: Direct Notion / Airtable Integration:** Auto-populate a database with video clips, embedded players, and categorized notes with 1 click.
- **V3: Auto-Generated Presentation Slides:** Turn extracted key moments into downloadable Canva or PDF presentation slides.
- **V4: Multi-Lingual Subtitles & Dubbing:** Translate and export high-insight clips into 10+ languages automatically.

---

## 10. Developer Execution Checklist

- [ ] Set up Next.js App Router repository with TailwindCSS and Lucide.
- [ ] Connect Groq API client with structured JSON schema for insight extraction.
- [ ] Integrate YouTube transcript extraction service.
- [ ] Build synchronized video player with timestamp jumping.
- [ ] Implement text export templates (LinkedIn post, tweet thread, executive summary).
- [ ] Configure Stripe customer portal and webhook handlers.
- [ ] Deploy to Vercel and verify production response latency under 3 seconds.
