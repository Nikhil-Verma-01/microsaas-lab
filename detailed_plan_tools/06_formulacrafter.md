# VISION.md: FormulaCrafter

> **Tagline:** Natural-Language Excel & Google Sheets Formula Studio & Syntax Explainer  
> **Target Audience:** Financial analysts, accountants, small business owners, administrative coordinators  
> **Status:** Stage 1 Product Specification & Architecture Blueprint  
> **Repository Role:** Single Source of Truth (`VISION.md`) for Solo Developer Execution

---

## 1. Executive Summary & Core Philosophy

**FormulaCrafter** is an instant AI-powered formula assistant designed specifically for office professionals who work in Microsoft Excel and Google Sheets.

Every single day, millions of office workers, financial analysts, and small business owners waste hours wrestling with complex nested formulas: `INDEX(MATCH())`, `XLOOKUP`, nested `IF(AND())`, dynamic arrays, and RegEx text extractors. When formulas break or return `#N/A`, users are forced to wade through confusing Reddit threads or StackOverflow discussions.

FormulaCrafter provides an **instant, specialized formula studio**:
1. **Plain-English Generation:** Users describe what they want to calculate or look up, and receive verified, error-free spreadsheet formulas in under 300 milliseconds.
2. **Interactive Syntax Breakdown:** Demystifies formulas by explaining every parameter, range, and logic condition step-by-step.
3. **Dual Monetization:** Generates consistent high-CPM B2B Google AdSense revenue alongside a **$6/month Pro Tier** offering an official Microsoft Excel Web Add-in.

---

## 2. Problem Statement & Real-World Validation

### The Core Friction
Spreadsheets run the global economy, but advanced formula syntax is rigid, unforgiving, and poorly documented. A missing comma, incorrect range lock (`$A$1`), or subtle regional formatting difference (US comma `,` vs European semicolon `;`) breaks multi-tab business models.

### Empirical Evidence & Grounded Demand
Office professionals frequently ask for specialized, dependable formula assistance:
> *"AI for Excel - Does it work, which one is best? Advanced Excel users spend excessive time manually constructing complex formulas for financial modeling."*  
> **Source:** Reddit `r/excel`

### Why Existing Alternatives Fail
- **Generic ChatGPT / Claude:** Frequently hallucinates formulas that don't exist in Excel, defaults to US syntax when European users need semicolons, and lacks contextual spreadsheet awareness.
- **Microsoft Copilot for 365:** Restricted to expensive enterprise corporate licenses ($30/user/month on top of M365 commitments) that small businesses, students, and freelancers cannot access.
- **Online Formula Cheatsheets:** Static and incapable of adapting to specific custom column layouts.

---

## 3. The Unfair Advantage & Differentiated Wedge

### The Differentiated Wedge
**Interactive Spreadsheet Context & Instant Validation.** Rather than just spitting out a formula string, FormulaCrafter allows users to paste two sample rows, choose their target app (Excel vs Google Sheets), select their locale (Comma vs Semicolon), and receive verified formulas with live mock-evaluation previews.

```text
[ Generic Chatbots ]                       [ FormulaCrafter ]
  * Hallucinates unsupported functions       * Verified Excel & Google Sheets syntax
  * Ignores regional semicolon locales      * 1-Click US (`,`) vs European (`;`) toggle
  * No visual argument breakdown            * Interactive parameter-by-parameter breakdown
  * Slow 5-10s streaming latency            * Instant <300ms inference via Groq
```

---

## 4. End-to-End User Experience & Wireframe Flow

### The 4-Step User Journey
1. **Target Selection:** User toggles their spreadsheet environment:
   - Platform: `[Microsoft Excel]` or `[Google Sheets]`
   - Regional Syntax: `[Comma ,]` (US/UK) or `[Semicolon ;]` (EU/LatAm)
2. **Natural Language Input:**
   - User types request: *"Find the price in Column C where Column A matches the customer ID in cell E2 and the order date in Column B is in 2026."*
   - Optional: Paste 2 sample rows of header data for exact column name recognition.
3. **Instant Output in <300ms:**
   - Displays clean formula: `=XLOOKUP(1, (A:A=E2)*(YEAR(B:B)=2026), C:C, "Not Found")`
   - **1-Click Copy** button with instant confirmation.
4. **Interactive Parameter Explainer:**
   - Highlights each segment:
     - `1`: The lookup value for multi-criteria boolean multiplication.
     - `(A:A=E2)*(YEAR(B:B)=2026)`: The combined criteria array.
     - `C:C`: The return array containing the target price.
     - `"Not Found"`: The friendly fallback value if no record matches.

---

## 5. Technical Architecture & Tech Stack

### Recommended Stack
- **Frontend Framework:** Next.js (App Router) + TailwindCSS.
- **Syntax Highlighting:** Prism.js with custom formula lexer for Excel/Sheets.
- **LLM Engine:** Groq Cloud API running `qwen/qwen3.8-27b` (provides extreme sub-300ms inference speeds at minimal token costs).
- **Prompt Architecture:** Strict system prompts with few-shot examples for array formulas, dynamic spills, regex, and legacy compatibility.
- **Hosting:** Vercel (Edge Functions).

### Architectural Diagram
```mermaid
flowchart TD
    User["Office Professional"] --> UI["FormulaCrafter Web Studio"]
    UI --> Prompt["Prompt Engineering & Locale Formatter"]
    Prompt --> Groq["Groq API (Qwen 27B / <300ms)"]
    Groq --> Parser["Formula Syntax Validator & Parameter Splitter"]
    Parser --> UI
    UI -.-> Ads["B2B / Finance Google AdSense Units ($15-$25 CPM)"]
    UI -.-> Addin["$6/mo Pro Excel Add-in Checkout"]
```

---

## 6. Two-Week Solo MVP Implementation Roadmap

- **Days 1–3: Prompt Engineering & Syntax Grammar**  
  Develop specialized system prompts that enforce 100% valid Excel and Google Sheets syntax. Build the regional locale converter (converting `,` to `;` and function translations).

- **Days 4–7: Interactive Studio UI & Copy Workflow**  
  Build the prompt input interface, platform switcher, live syntax highlighter, parameter-by-parameter breakdown cards, and 1-click copy buttons.

- **Days 8–10: Programmatic Formula SEO Library**  
  Auto-generate 80+ high-volume search landing pages (`/how-to-do-xlookup-two-criteria`, `/vlookup-case-sensitive-excel`, `/extract-text-between-parentheses-google-sheets`).

- **Days 11–14: AdSense Banners & Pro Add-in Waitlist**  
  Integrate Google AdSense B2B units. Add Stripe billing modal for the $6/month Pro plan (unlimited queries + Excel Web Add-in access). Deploy to production.

---

## 7. SEO, Distribution & Organic Growth Playbook

### High-Intent Search Keywords
- `ai tool to write excel formulas`
- `plain english to excel formula generator`
- `xlookup multiple criteria formula builder`
- `google sheets formula generator online free`
- `how to write complex nested if formula excel`

### Programmatic SEO Strategy
Spreadsheet formula searches represent some of the highest-intent organic traffic on the web. Create programmatic pages for every common formula problem:
- Formula definition and syntax breakdown.
- Copyable example formula.
- Embedded interactive generator pre-loaded with that problem context.

### Community Launch Playbook
- **Reddit (`r/excel`, `r/accounting`, `r/FinancialCareers`, `r/googlesheets`):** Share a free link: *"I got tired of ChatGPT giving me broken Excel formulas so I built a free, instant formula generator that handles European semicolons and explains each parameter."*
- **TikTok & Instagram Reels:** Short 20-second screen recordings showing: *"How to write an impossible XLOOKUP in 3 seconds using plain English."*

---

## 8. Monetization Blueprint & Passive Income Model

### Monetization Channels
1. **Google AdSense Display Ads:** B2B, finance, accounting, and SaaS advertisers pay premium CPMs (**$12 to $25 CPM**) for spreadsheet and office productivity traffic.
2. **$6/Month Pro Subscription:** Unlocks unlimited formula generation, RegEx generators, VBA / Google Apps Script macro generators, and the official Microsoft Excel Web Add-in.

### Projected Passive Revenue Milestones
- **15,000 monthly visits:** ~$300 AdSense + $600 Pro subscriptions = **$900/month**
- **60,000 monthly visits:** ~$1,400 AdSense + $2,400 Pro subscriptions = **$3,800/month**
- **250,000 monthly visits:** ~$6,000 AdSense + $9,500 Pro subscriptions = **$15,500/month**

---

## 9. Long-Term Evolution & Post-Launch Horizons

- **V2: Reverse Explainer Mode:** Paste a 400-character nested legacy formula and get an instant plain-English breakdown of what it does.
- **V3: Macro & VBA Studio:** Generate custom Excel VBA macros and Google Apps Script functions from plain-English descriptions.
- **V4: Official Microsoft Excel Store Add-in:** Seamless taskbar side-panel inside desktop Microsoft Excel.
