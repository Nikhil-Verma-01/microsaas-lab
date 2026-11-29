# VISION.md: AgeWealthCheck

> **Tagline:** Private, In-Browser Age-Based Net Worth & Financial Milestone Benchmark Calculator  
> **Target Audience:** Working professionals, tech workers, mid-career earners, and FIRE enthusiasts (Ages 22–55)  
> **Status:** Stage 1 Product Specification & Architecture Blueprint  
> **Repository Role:** Single Source of Truth (`VISION.md`) for Solo Developer Execution

---

## 1. Executive Summary & Core Philosophy

**AgeWealthCheck** is an ultra-fast, private, in-browser financial benchmarking calculator designed to answer one of the most common and anxiety-inducing questions of modern working adults: **"Am I doing okay financially for my age?"**

Most existing net worth calculators force users to link their bank accounts, sign up with an email, or navigate invasive sales funnels for expensive wealth management services. AgeWealthCheck takes the exact opposite approach:
1. **100% Client-Side Privacy:** Zero account creation, zero server databases, zero credential linking. All calculations happen instantly in the user's browser.
2. **Empirical Benchmarking:** Real-time percentile rankings calculated against official Federal Reserve Survey of Consumer Finances (SCF) census deciles rather than arbitrary rules of thumb.
3. **High-Yield Monetization via AdSense & Affiliates:** Designed specifically to capture massive organic search traffic on finance queries ($18–$35+ AdSense CPMs) and convert high-intent users into High-Yield Savings Account (HYSA) and investment brokerage affiliate referrals ($50–$150 CPA).

---

## 2. Problem Statement & Real-World Validation

### The Core Friction
Adults between ages 22 and 55 constantly compare their financial progress against peers, but they lack an objective, anonymous, and reliable benchmark. Financial status is culturally taboo to discuss with friends, and users are terrified of sharing exact balance figures on social platforms.

### Empirical Evidence & Grounded Demand
During research on user communities, this friction appeared as a repeated demand:
> *"Is there an online tool to gauge your financial health for your age? I find myself posting anonymous financial numbers on Reddit forums just to get a basic sanity check from strangers."*  
> **Source:** Reddit `r/personalfinance` & `r/financialindependence`

### Why Existing Alternatives Fail
- **Banking Apps (Empower, Mint, Rocket Money):** Demand full bank/plaid credentials, continuously spam users with loan offers, and monetize by selling aggregated consumer spending data.
- **Financial Advisory Portals:** Intimidating 15-step questionnaires that hide results behind a mandatory phone number / lead capture form.
- **Reddit & Forum Threads:** Unstandardized, prone to selection bias (where top commenters exaggerate wealth), causing imposter syndrome and confusion.

---

## 3. The Unfair Advantage & Differentiated Wedge

### The Differentiated Wedge
**Zero-Login Anonymous Transparency.** The user lands on the page, slides their age, inputs four numbers, and within 3 seconds sees exactly where they rank among their age peers on a clean visual spider chart and percentile gauge.

```text
[ Traditional Wealth Portals ]             [ AgeWealthCheck ]
  * Require bank login / Plaid               * 100% in-browser, no bank credentials
  * Capture email & sell lead data           * Zero registration, completely anonymous
  * Biased arbitrary advice                  * Grounded in Federal Reserve SCF Census Data
  * Slow, intrusive onboarding                * Results rendered in under 3 seconds
```

---

## 4. End-to-End User Experience & Wireframe Flow

### The 4-Step User Journey
1. **Age Selection:** The user lands on the homepage and adjusts a smooth, tactile slider to their current age (e.g., 29).
2. **Four Clean Number Inputs:**
   - **Annual Pre-Tax Income** (e.g., $75,000)
   - **Liquid Cash & Emergency Fund** (e.g., $18,000)
   - **Retirement & Investment Balances** (401k, IRA, Brokerage: e.g., $45,000)
   - **Non-Mortgage Debt** (Student loans, credit cards, auto loans: e.g., $12,000)
3. **Instant Visual Benchmark Output:**
   - **Percentile Gauge:** "You are in the **68th percentile** for net worth among 25–29 year olds."
   - **Radar / Spider Chart:** Compares the user's Savings Ratio, Debt-to-Income, and Retirement Multiple against Median and Top 20% benchmarks.
4. **Actionable Milestone Scorecard:**
   - Displays clear next steps: *"Your Emergency Fund is in the 82nd percentile (Strong), but Retirement Multiple is at 0.6x salary (Target for age 30 is 1.0x). Recommendation: Increase monthly retirement contribution by $150 to hit the 80th percentile."*
   - Includes a 1-click **"Download Anonymous Financial Summary Card"** (PNG/PDF).

---

## 5. Technical Architecture & Tech Stack

### Recommended Stack
- **Frontend Framework:** Next.js (App Router) or Vite + React with TypeScript.
- **Styling & Components:** TailwindCSS + Lucide-React + Radix UI slider primitives.
- **Data Visualization:** Recharts or Chart.js for responsive gauges and spider/radar charts.
- **Data Engine:** Embedded static JSON datasets compiled from the Federal Reserve Survey of Consumer Finances (SCF) and US Census Bureau income deciles.
- **Hosting:** Cloudflare Pages or Vercel (100% static edge hosting, $0 operating cost).

### Architectural Flow
```mermaid
flowchart TD
    User["User Browser"] --> UI["Interactive Slider & Input Form"]
    UI --> Engine["In-Browser SCF Decile Scoring Engine"]
    Engine --> Charts["Dynamic Percentile Gauge & Radar Chart"]
    Charts --> Output["Milestone Checklist & Anonymous PDF Export"]
    UI -.-> Ads["Google AdSense Finance Units ($25+ CPM)"]
    Output -.-> Affiliates["HYSA & Brokerage Affiliate Cards"]
```

---

## 6. Two-Week Solo MVP Implementation Roadmap

- **Days 1–3: Statistical Engine & Data Normalization**  
  Extract and clean Federal Reserve SCF deciles across 5-year age bands (20–24, 25–29, 30–34, etc.). Write deterministic scoring algorithms in pure TypeScript for Net Worth, Savings Multiple, and Debt Ratio.

- **Days 4–7: Interactive UI & Data Visualizations**  
  Build responsive age slider, numerical inputs with currency formatting, dynamic SVG Gauge and Radar charts with Recharts, and instant milestone scorecards.

- **Days 8–10: Programmatic SEO & Landing Pages**  
  Generate 35 programmatic landing pages (`/net-worth-at-25`, `/net-worth-at-30`, `/how-much-savings-at-35`) with pre-populated median statistics and FAQ structured data schema.

- **Days 11–14: AdSense, Affiliate Cards & Production Launch**  
  Integrate Google AdSense display ad slots (sidebar banner and below-results card). Embed verified affiliate referral cards (Wealthfront HYSA, Robinhood, Vanguard). Deploy to Cloudflare Pages.

---

## 7. SEO, Distribution & Organic Growth Playbook

### High-Intent Search Keywords
- `financial health score calculator by age`
- `net worth percentile calculator age 30`
- `average retirement savings by age 35`
- `how much should i have saved by 30 calculator`
- `am i behind on retirement savings benchmark`

### Programmatic SEO Strategy
Build standalone landing pages for every age from 21 to 60. Each page features:
- The median and average net worth for that exact age.
- Common milestones (e.g. "At age 30, the recommended savings benchmark is 1x annual salary").
- A pre-set interactive calculator encouraging visitors to test their numbers immediately.

### Community Launch Playbook
- **Reddit (`r/personalfinance`, `r/FIRE`, `r/povertyfinance`):** Post a free, non-commercial link: *"I built an anonymous, no-login calculator using Federal Reserve SCF data to check your net worth percentile by age without saving any data."*
- **Product Hunt:** Launch focusing on the privacy aspect: *"The first financial benchmark tool that doesn't ask for your bank login or email."*

---

## 8. Monetization Blueprint & Passive Income Model

### Monetization Channels
1. **Google AdSense Display Ads:** Personal finance and wealth management represent the highest-paying niche on the AdSense network, routinely paying **$18 to $35+ CPMs** in US/UK/CA traffic.
2. **High-Yield Savings & Brokerage Affiliate Offers:** Contextual recommendations based on user results (e.g. If user has > $15,000 in liquid cash: *"Earn 4.5% APY on your emergency fund with Wealthfront / Marcus"* — paying **$50 to $150 CPA per approved account**).

### Projected Passive Revenue Milestones
- **10,000 monthly visits:** ~$300 AdSense + $600 affiliate conversions = **$900/month**
- **50,000 monthly visits:** ~$1,500 AdSense + $3,000 affiliate conversions = **$4,500/month**
- **200,000 monthly visits:** ~$6,000 AdSense + $12,000 affiliate conversions = **$18,000/month**

---

## 9. Long-Term Evolution & Post-Launch Horizons

- **V2: International Datasets:** Add country toggles for United Kingdom (ONS data), Canada (StatsCan), Australia, and India.
- **V3: FIRE (Financial Independence) Horizon Simulator:** Calculate exact projected retirement age based on current savings rate.
- **V4: Printable Annual Financial Snapshot:** Generate an aesthetic, anonymized 1-page PDF dossier for annual personal record-keeping.
