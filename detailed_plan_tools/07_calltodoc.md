# VISION.md: CallToDoc

> **Tagline:** Client Discovery Call to Structured Google Doc & Proposal Automator  
> **Target Audience:** Digital agency owners, freelance consultants, web designers, sales closers  
> **Status:** Stage 1 Product Specification & Architecture Blueprint  
> **Repository Role:** Single Source of Truth (`VISION.md`) for Solo Developer Execution

---

## 1. Executive Summary & Core Philosophy

**CallToDoc** eliminates the most tedious administrative burden of freelance consulting and agency work: **turning client onboarding calls into formatted project briefs and proposals.**

After every 45-minute discovery call, consultants spend another 30 to 60 minutes listening back to audio recordings, organizing disjointed notes, formatting a Google Doc proposal with deliverables and budgets, and typing a follow-up email.

CallToDoc automates this entire pipeline into a single **30-second workflow**:
1. **Agency Template Grounding:** Rather than generating generic summaries, CallToDoc extracts client constraints, project deliverables, and timelines into the user's *exact* agency Google Doc template.
2. **Direct Google Docs Cloud Export:** Creates a beautifully formatted, styled document directly inside the user's Google Drive via official Google APIs in 1 click.
3. **High-LTV Micro-SaaS Model:** A generous freemium model (3 free documents per month with footer attribution) converting into a **$14/month Pro Plan** for unlimited documents and custom agency branding.

---

## 2. Problem Statement & Real-World Validation

### The Core Friction
Agency owners win deals based on speed and professionalism. Sending a structured, polished proposal within 2 hours of a discovery call dramatically increases close rates. However, manually transcribing and formatting proposals is exhausting and burns valuable billable hours.

### Empirical Evidence & Grounded Demand
Agency founders repeatedly seek automation for this exact process:
> *"I'm doing client calls for my agency. I want AI to fill out a pre-written Google Doc based on the call and then send that document to the client after the call. Is there an AI tool or automation for this? What's the simplest and cheapest way to do this?"*  
> **Source:** Reddit `r/Entrepreneur` & `r/freelance`

### Why Existing Alternatives Fail
- **Otter.ai / Fireflies.ai:** Produce massive, raw transcript text dumps with timestamped speeches, but cannot synthesize information into structured client briefs or format Google Docs.
- **Zapier / Make Automations:** Fragile multi-step webhook integrations that break constantly when transcript formatting changes or character limits are exceeded.
- **Generic ChatGPT Prompts:** Requires manual copy-pasting, loses bolding/headings, and requires users to manually create and format a Google Doc anyway.

---

## 3. The Unfair Advantage & Differentiated Wedge

### The Differentiated Wedge
**Pre-Built Agency Document Templates with Direct Google Docs Integration.** CallToDoc bridges raw audio and polished Google Docs. The user selects a document blueprint (Website Redesign Brief, SEO Audit Proposal, Fractional CTO Scope of Work), and the engine maps extracted client needs directly into formatted headings, bullet points, deliverables tables, and budget estimates.

```text
[ Raw AI Transcribers ]                     [ CallToDoc ]
  * 4,000 words of unformatted text           * Polished 3-page structured Google Doc
  * No template grounding                     * Custom agency template mapping
  * Manual copy-paste into Google Docs        * 1-Click direct Google Drive export
  * Separate email drafting required          * Ready-to-send client follow-up email
```

---

## 4. End-to-End User Experience & Wireframe Flow

### The 4-Step User Journey
1. **Audio or Transcript Ingestion:**
   - User uploads an MP3/M4A call recording, or pastes text from Zoom / Google Meet / Teams transcripts.
2. **Template Selection:**
   - Chooses a pre-built agency blueprint or creates a custom template:
     - `Client Discovery Brief`
     - `Project Scope of Work (SOW)`
     - `Consulting Proposal & Deliverables`
     - `Weekly Client Status Memo`
3. **Extraction & Review Preview:**
   - In 15 seconds, the web interface previews the extracted sections:
     - **Client Objectives & Key Goals**
     - **Pain Points with Current Setup**
     - **Agreed Deliverables & Out-of-Scope Items**
     - **Estimated Timeline & Budget Discussion**
     - **Client-Ready Follow-up Email Draft**
4. **1-Click Export to Google Docs:**
   - Clicking *"Create Google Doc"* authenticates via Google OAuth, generates a new document in their Google Drive with clean typography and tables, and copies the share link to clipboard.

---

## 5. Technical Architecture & Tech Stack

### Recommended Stack
- **Frontend Framework:** Next.js (App Router) + TailwindCSS.
- **Authentication & Storage:** Supabase (User authentication, template storage, and document history).
- **Google Cloud API:** Official Google Docs REST API & Google Drive API (OAuth 2.0).
- **Transcription & LLM Engine:**
  - Groq API / OpenAI Whisper API for audio transcription.
  - Groq Cloud (`qwen/qwen3.8-27b`) for structured JSON schema extraction.
- **Hosting:** Vercel (Edge Functions).

### Architectural Diagram
```mermaid
flowchart TD
    Audio["Call Audio / Transcript"] --> Whisper["Audio Transcription Engine"]
    Whisper --> LLM["Groq LLM Template Extractor"]
    LLM --> Structured["Structured JSON Project Blueprint"]
    Structured --> GDocs["Google Docs API Generator"]
    GDocs --> Drive["Formatted Document in User Google Drive"]
    Structured --> Email["Client Follow-Up Email Drafter"]
    Drive -.-> Stripe["$14/mo Pro Subscription (Stripe)"]
```

---

## 6. Two-Week Solo MVP Implementation Roadmap

- **Days 1–3: Transcription & Extraction Architecture**  
  Implement audio upload and Whisper transcription. Design structured JSON schemas for agency discovery documents and test extraction accuracy on sample client calls.

- **Days 4–7: Google Docs API Integration**  
  Implement Google OAuth 2.0 flow (`docs` and `drive.file` scopes). Write document builder creating native Google Docs headings, styled tables, bullet lists, and callout blocks.

- **Days 8–10: Template Customizer & Email Drafter**  
  Build visual template editor allowing users to add custom headers and prompts. Add the 1-click client follow-up email generator.

- **Days 11–14: Stripe Billing & Production Launch**  
  Integrate Stripe subscription checkout (3 free docs/mo, $14/mo Pro Plan). Deploy to Vercel and publish showcase launch video on Twitter and LinkedIn.

---

## 7. SEO, Distribution & Organic Growth Playbook

### High-Intent Search Keywords
- `fill out google doc from call transcript`
- `client discovery call to proposal generator`
- `automate meeting notes to google doc template`
- `turn zoom transcript into client brief`
- `agency client call summary tool online`

### Organic Content Marketing Strategy
- Target digital agency owners and freelance web developers:
  - *"How to Send a Client Proposal 30 Minutes After Your Discovery Call"*
  - *"The Ideal Client Onboarding Checklist for Web Agencies"*
  - *"How to Automate Scope of Work Documents Using AI"*

### Community Launch Playbook
- **Reddit (`r/Entrepreneur`, `r/freelance`, `r/agency`, `r/webdev`):** Post a behind-the-scenes case study: *"How I automated my client discovery calls to generate a branded Google Doc and email draft in 30 seconds."*
- **Twitter / X & LinkedIn:** Share a 40-second screen recording demonstrating an audio file turning into a formatted Google Doc with live tables.

---

## 8. Monetization Blueprint & Passive Income Model

### Monetization Channels
1. **Freemium Micro-SaaS Tier ($14/month or $120/year):**
   - **Free Plan:** 3 documents per month with a small footer link (*"Generated by CallToDoc"*).
   - **Pro Plan ($14/mo):** Unlimited documents, custom agency logo branding, unlimited custom templates, and direct client email sending.
2. **Agency Team Tier ($39/month):** Shared workspace for 5 team members / account managers.

### Projected Passive Revenue Milestones
- **50 active paid subscribers:** **$700/month**
- **250 active paid subscribers:** **$3,500/month**
- **1,000 active paid subscribers:** **$14,000/month**

---

## 9. Long-Term Evolution & Post-Launch Horizons

- **V2: Live Meeting Bot:** Auto-join Zoom and Google Meet calls and generate the Google Doc the moment the call ends.
- **V3: Contract & E-Signature Integration:** Auto-generate an invoice or signature link alongside the proposal.
- **V4: Notion & ClickUp Sync:** Push deliverables directly into client project boards in Notion, Trello, or ClickUp.
