# VISION.md: WinLog

> **Tagline:** Frictionless Daily Achievement Tracker & Annual Performance Brag Sheet Generator  
> **Target Audience:** Remote knowledge workers, corporate employees, software engineers, solopreneurs facing performance appraisals  
> **Status:** Stage 1 Product Specification & Architecture Blueprint  
> **Repository Role:** Single Source of Truth (`VISION.md`) for Solo Developer Execution

---

## 1. Executive Summary & Core Philosophy

**WinLog** solves a universal career anxiety: **forgetting your achievements when annual performance reviews, promotion cycles, and resume updates arrive.**

Throughout the year, professionals fix critical bugs, land new clients, streamline processes, and save companies money. Yet, when annual appraisal season arrives 12 months later, they struggle to remember what they accomplished three weeks ago, leading to under-promotions, mediocre raises, and imposter syndrome.

WinLog turns achievement logging into a **10-second daily micro-habit**:
1. **Frictionless Daily Logging:** A clean, distraction-free input box: *"What did you win or ship today?"* With instant hashtag categorization (`#shipped`, `#client`, `#saved_money`, `#leadership`).
2. **Calendar Streak & Momentum:** Visual gamification that celebrates consistency without overwhelming the user with complex task hierarchies.
3. **1-Click Executive Brag Sheet Generator:** Synthesizes 365 days of micro-wins into an executive-ready, metric-grounded performance dossier formatted for corporate HR reviews or client retrospectives.

---

## 2. Problem Statement & Real-World Validation

### The Core Friction
Knowledge workers rely on messy notes apps, scattered Slack messages, or memory to capture what they did. When performance review season hits, spending hours digging through calendar events and git commits creates immense stress and often results in poorly articulated accomplishments.

### Empirical Evidence & Grounded Demand
Employees and professionals actively seek this dedicated utility:
> *"Is there a tool to log daily achievements? I do great work throughout the year, but when review time comes, I completely blank on my accomplishments. Note apps get buried, and Jira/Asana are too clunky. I just want a simple tool to log daily wins for an easy year-end retrospective."*  
> **Source:** Reddit `r/careerguidance` & `r/productivity` (Evidence ID: `web:61483868297b7677`)

### Why Existing Alternatives Fail
- **Apple Notes / Notion:** Notes get lost in an unorganized sea of grocery lists, random links, and meeting notes; no structured metrics or year-end rollups.
- **Corporate HR Software (Lattice, Culture Amp):** Overly formal, monitored by management, and intimidating. Users will not write honest, granular daily wins into company-owned surveillance tools.
- **Traditional To-Do Lists (Todoist, TickTick):** Focused on forward-looking tasks, automatically hiding or deleting completed items rather than celebrating and categorizing them as permanent career assets.

---

## 3. The Unfair Advantage & Differentiated Wedge

### The Differentiated Wedge
**The "Done List" Philosophy + AI Appraisal Synthesis.** WinLog is not a to-do list; it is a **Done List**. It couples zero-friction daily capture with an AI-powered appraisal synthesizer that transforms raw notes (e.g. *"fixed checkout bug that crashed for Safari users"*) into executive impact statements (e.g. *"Resolved critical payment gateway vulnerability affecting iOS traffic, preventing cart abandonment for ~15% of active buyers"*).

```text
[ Traditional Note Apps ]                     [ WinLog ]
  * Forward-looking to-do lists                 * Retrospective "Done List" for wins
  * Raw, unformatted scratchpads                * Tagged by career impact & category
  * Buried among general notes                  * Dedicated career asset vault
  * Manual end-of-year review compilation       * 1-Click Executive Brag Sheet PDF
```

---

## 4. End-to-End User Experience & Wireframe Flow

### The 4-Step User Journey
1. **Daily 10-Second Log:**
   - User receives a daily notification or opens the PWA: *"What went well today?"*
   - Types: *"Launched new onboarding flow, cut dropoff by 8% #product #metric"*
   - System auto-saves, awards daily streak point, and logs timestamp.
2. **Visual Momentum Dashboard:**
   - Interactive calendar heatmap (GitHub-style contribution grid) visualizing days logged.
   - Categorical breakdown: *Engineering (42%), Mentorship (18%), Process Optimization (24%)*.
3. **Weekly & Monthly Digests:**
   - Automatic Friday afternoon summary email: *"Here is everything you shipped this week!"* reinforcing career momentum and psychological well-being.
4. **1-Click Year-End Brag Sheet Export:**
   - User selects date range (e.g., Q4 or full year) and target format (Corporate Appraisal, Resume Bullets, Client Case Study).
   - Engine generates a polished PDF dossier with executive summaries, metrics, and itemized evidence.

---

## 5. Technical Architecture & Tech Stack

### Recommended Stack
- **Frontend Framework:** Next.js (App Router) + TailwindCSS + Shadcn UI.
- **Offline / Local Persistence:** IndexedDB + PWA service workers for offline-first logging with Supabase cloud sync.
- **Authentication:** Supabase Auth (Magic link / Google OAuth).
- **AI Synthesis Engine:** Groq Cloud (`qwen/qwen3.8-27b`) for transforming informal notes into executive performance review metrics.
- **Export Engine:** `@react-pdf/renderer` or Puppeteer for high-res PDF Brag Sheet generation.
- **Hosting:** Vercel.

### Architectural Diagram
```mermaid
flowchart TD
    User["User Daily Input (10 seconds)"] --> Log["IndexedDB / Supabase Store"]
    Log --> Heatmap["Contribution Heatmap & Categorizer"]
    Heatmap --> Weekly["Friday Win Summary Email"]
    Log --> Evaluator["Groq AI Impact Synthesizer"]
    Evaluator --> BragSheet["Polished Executive Brag Sheet PDF"]
    BragSheet -.-> Paywall["$9 One-Time PDF Export / $4/mo Pro"]
```

---

## 6. Two-Week Solo MVP Implementation Roadmap

- **Days 1–3: Core Frictionless Logging Interface**  
  Build clean minimalist interface with quick keyboard shortcuts (`Ctrl+Enter` to submit). Setup Supabase authentication and daily entry table.

- **Days 4–7: Heatmap Grid & Category Tagging**  
  Implement GitHub-style streak visualization, hashtag parsing (`#tag`), and interactive timeline filter.

- **Days 8–10: AI Impact Synthesizer & Friday Email Digest**  
  Hook up Groq prompt to convert raw wins into executive appraisal bullet points. Setup Resend/SendGrid cron job for Friday win digests.

- **Days 11–14: PDF Brag Sheet Exporter & Stripe Billing**  
  Build `@react-pdf/renderer` dossier layout. Integrate Stripe for $9 one-off export unlock and $4/mo Pro subscription. Launch on Product Hunt and LinkedIn.

---

## 7. SEO, Distribution & Organic Growth Playbook

### High-Intent Search Keywords
- `daily achievement tracker app free`
- `how to track wins for performance review`
- `brag document template generator`
- `done list app for professionals`
- `log daily accomplishments at work online`

### Organic Content Marketing Strategy
- Target remote professionals, tech workers, and corporate climbers:
  - *"Why You Need a 'Brag Sheet' Long Before Performance Review Season"*
  - *"How I Used a Daily Done-List to Negotiate a 20% Salary Raise"*
  - *"The Science of the Done-List: Beating Imposter Syndrome at Work"*

### Community Launch Playbook
- **Reddit (`r/jobs`, `r/careerguidance`, `r/cscareerquestions`):** Share a practical guide on compiling an unassailable annual review dossier, introducing WinLog as a free tool to automate it.
- **Hacker News & Product Hunt:** Launch as *"Show HN: WinLog – A minimalist Done-List that turns daily work into an annual brag sheet."*

---

## 8. Monetization Blueprint & Passive Income Model

### Monetization Channels
1. **Freemium Micro-SaaS Model:**
   - **Free Plan:** Unlimited daily logging, calendar streak view, weekly recap emails.
   - **Pro Subscription ($4/month or $36/year):** Unlimited AI impact rewrites, multi-category tagging, and quarterly PDF exports.
2. **One-Time Micro-Transaction ($9 per export):**
   - For users who only want to export their Brag Sheet once a year without subscribing to a recurring plan.
3. **AdSense / High-Dwell Display:** Clean, unintrusive productivity sponsor banners on daily review pages.

### Projected Passive Revenue Milestones
- **100 paid active users / 50 one-off exports:** **$850/month**
- **500 paid active users / 200 one-off exports:** **$3,800/month**
- **1,500 paid active users / 600 one-off exports:** **$11,400/month**

---

## 9. Long-Term Evolution & Post-Launch Horizons

- **V2: Slack & Discord Bot:** Type `/win Closed ACME deal for $12k` directly inside workplace chat without opening the browser.
- **V3: GitHub / Jira Integration:** Automatically pulls closed pull requests and resolved tickets into your daily draft wins.
- **V4: Team & Manager Portals:** Small teams can share peer wins and celebrate team achievements on a shared company kudos wall.

---

## 10. Developer Execution Checklist

- [ ] Scaffold Next.js project with TailwindCSS and offline PWA manifest.
- [ ] Implement quick-entry text box with keyboard shortcut listener.
- [ ] Connect Supabase PostgreSQL schema with RLS (Row Level Security).
- [ ] Build GitHub-style calendar contribution heatmap.
- [ ] Integrate Groq LLM API for corporate impact statement translation.
- [ ] Design printable PDF Brag Sheet template with React-PDF.
- [ ] Integrate Stripe Checkout for one-off and monthly subscriptions.
- [ ] Deploy to Vercel and verify instant page load speed.
