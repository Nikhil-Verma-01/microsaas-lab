# VISION.md: SiteTrustScore

> **Tagline:** Instant 1-Click E-Commerce & Website Legitimacy Scam Inspector  
> **Target Audience:** Online shoppers, everyday consumers, deal hunters, elderly internet users  
> **Status:** Stage 1 Product Specification & Architecture Blueprint  
> **Repository Role:** Single Source of Truth (`VISION.md`) for Solo Developer Execution

---

## 1. Executive Summary & Core Philosophy

**SiteTrustScore** is an instant, consumer-friendly web tool that answers a high-stakes question: **"Is this online store legit, or is it a scam?"**

With the explosion of AI-generated fake shopping stores advertised on TikTok, Instagram, and Facebook, millions of consumers encounter unfamiliar websites offering unrealistic discounts. Consumers do not know how to inspect WHOIS domain records, check SSL certificate authorities, or review server hosting indicators.

SiteTrustScore transforms technical domain forensics into a simple, beautiful **1–100 Trust Score with clear red/yellow/green safety badges** in under 2 seconds:
1. **Instant Clarity:** Users paste a URL and immediately receive a plain-English safety verdict (e.g., *"HIGH RISK: Domain was registered 12 days ago in Iceland with hidden contact information"*).
2. **Massive Organic Search Capture:** Captures high-volume search queries like *"is [brand/domain] legit"* and *"is this website safe to order from"*.
3. **Dual Passive Income Engine:** High-volume Google AdSense display advertising combined with high-payout **Cybersecurity, Antivirus & VPN affiliate partnerships ($40–$90 CPA)**.

---

## 2. Problem Statement & Real-World Validation

### The Core Friction
Non-technical online shoppers see enticing ads for discounted shoes, electronics, or clothes. They want to buy, but fear losing their money, receiving cheap counterfeit goods, or having their credit card stolen.

### Empirical Evidence & Grounded Demand
This exact problem is one of the most frequently asked questions across consumer communities:
> *"Is there a website that can help you check if a company is legitimate? Users lack a simple, unified interface to verify the legitimacy of online companies or websites to avoid scams and fraud."*  
> **Source:** Quora & Reddit `r/Scams`

### Why Existing Alternatives Fail
- **Technical WHOIS Tools (ICANN, Whois.com):** Raw text dumps showing registrar strings, DNS servers, and IP addresses that mean nothing to everyday consumers.
- **Scamadviser:** Cluttered with aggressive, flashing pop-up ads, slow page load times, and confusing algorithmic ratings that often flag legitimate small businesses as suspicious.
- **Trustpilot:** Frequently manipulated by fake positive reviews purchased by scammers or review-bombing campaigns.

---

## 3. The Unfair Advantage & Differentiated Wedge

### The Differentiated Wedge
**The 2-Second Plain-English Audit.** Instead of drowning the user in technical jargon, SiteTrustScore aggregates four deterministic data signals (Domain Age, SSL Certificate Authority, IP Host Location, and Known Fraud Blacklists) and renders an instant visual checklist that anyone can understand.

```text
[ Technical WHOIS Lookup ]               [ SiteTrustScore ]
  * Cryptic text logs (DNS, nameservers)   * Visual 1-100 Trust Score & Badges
  * Technical expertise required           * Plain-English Safety Checklist
  * No fraud database aggregation          * Integrated threat blacklist checks
  * Zero shopping safety advice            * Clear "Safe to Buy" / "Do Not Buy" verdict
```

---

## 4. End-to-End User Experience & Wireframe Flow

### The 4-Step User Journey
1. **Single Input Bar:** User visits SiteTrustScore.com and pastes a domain or link (e.g. `trendy-clothing-sale.shop`).
2. **2-Second Multi-Vector Scan:**
   - **Domain Age:** Checks RDAP registration date (e.g., *"Registered 14 days ago"*).
   - **SSL Certificate:** Checks issuer (e.g. Let's Encrypt vs DigiCert Extended Validation).
   - **Hosting IP & Country:** Geolocation of the server and hosting provider.
   - **Security Flags:** Queries public phishing and malware threat feeds.
3. **The Trust Score Card:**
   - Visual circular dial displaying a score from **1 to 100**.
   - **Color Badges:**
     - `80–100 (Green): Verified & Established` (Domain active > 2 years, reputable SSL).
     - `50–79 (Yellow): Exercise Caution` (Newer domain, generic templates, limited history).
     - `0–49 (Red): High Risk / Likely Scam` (Registered < 30 days ago, known scam host).
4. **Safety Action Checklist:**
   - *"Did you see this store on a social media ad?"*
   - *"Do they offer PayPal or only raw credit card inputs?"*
   - *"Are contact phone numbers or real physical addresses provided?"*

---

## 5. Technical Architecture & Tech Stack

### Recommended Stack
- **Frontend Framework:** Next.js (App Router) + TailwindCSS.
- **Domain Inspection API:** Lightweight Node.js/Python serverless function using:
  - RDAP (Registration Data Access Protocol) for domain registration timestamps.
  - `crt.sh` / SSL Labs API for certificate verification.
  - MaxMind GeoLite2 for server IP geolocation.
- **Caching Layer:** Upstash Redis (caches domain audits for 7 days to eliminate redundant external lookups and achieve sub-second response times).
- **Hosting:** Cloudflare Pages or Vercel.

### Architectural Diagram
```mermaid
flowchart TD
    User["User"] --> Search["URL Search Input"]
    Search --> Cache{"Upstash Redis (7-Day Cache)"}
    Cache -- Hit --> Render["Instant Result UI"]
    Cache -- Miss --> API["Domain Audit Worker"]
    API --> RDAP["WHOIS / RDAP Query"]
    API --> SSL["SSL Cert Verification"]
    API --> Threat["Phishing Blacklists"]
    API --> ScoreEngine["Deterministic Scoring Algorithm"]
    ScoreEngine --> Cache
    ScoreEngine --> Render
    Render -.-> Ads["Google AdSense Ads"]
    Render -.-> VPN["Cybersecurity Affiliate Cards ($40-$80 CPA)"]
```

---

## 6. Two-Week Solo MVP Implementation Roadmap

- **Days 1–3: Domain Forensics Engine**  
  Implement the backend API querying RDAP for domain creation date, expiration, and registrar. Integrate SSL certificate checker and threat feed lookups with Redis caching.

- **Days 4–7: Scoring Algorithm & Frontend UI**  
  Formulate the weighted Trust Score algorithm (Domain Age 40%, SSL 20%, Server Reputation 20%, Contact/Blacklist 20%). Build high-contrast, responsive visual dial UI.

- **Days 8–10: Programmatic SEO Engine**  
  Create static directory architecture generating programmatic pages for popular queries (`/is-temu-legit`, `/is-shein-safe`, `/is-[domain]-a-scam`) with FAQ structured schema.

- **Days 11–14: AdSense & Affiliate Integration**  
  Embed Google AdSense ad units. Integrate high-payout cybersecurity and VPN affiliate cards (NordVPN, Malwarebytes, TotalAV). Deploy to production.

---

## 7. SEO, Distribution & Organic Growth Playbook

### High-Intent Search Keywords
- `check if website is legit or scam`
- `is this online store safe to buy from`
- `website scam detector tool online free`
- `is [website domain] a scam`
- `check domain age of online store`

### Programmatic SEO Strategy
Scam verification is an enormous programmatic search opportunity. The system automatically creates dedicated review pages for thousands of domains searched by users. When future users Google *"is [randomshop].com legit"*, SiteTrustScore ranks on Page 1 with instant structured data.

### Community Launch Playbook
- **Reddit (`r/Scams`, `r/eCommerce`, `r/OnlineShopping`):** Introduce the tool as a public service utility: *"I built a free tool to help people instantly check if an online store was created last week before entering credit card details."*
- **Consumer Protection Groups:** Share with elderly safety communities and anti-scam educators.

---

## 8. Monetization Blueprint & Passive Income Model

### Monetization Channels
1. **Google AdSense Display Ads:** High search query traffic on scam-related terms drives substantial impressions.
2. **Cybersecurity & VPN Affiliate Offers:** For users browsing unverified stores, show a contextual advisory card: *"Protect your identity and payment details with an encrypted VPN"* — paying **$40 to $90 CPA per signup**.

### Projected Passive Revenue Milestones
- **20,000 monthly visits:** ~$300 AdSense + $800 VPN affiliates = **$1,100/month**
- **100,000 monthly visits:** ~$1,800 AdSense + $4,500 affiliates = **$6,300/month**
- **500,000 monthly visits:** ~$9,000 AdSense + $20,000+ affiliates = **$29,000+/month**

---

## 9. Long-Term Evolution & Post-Launch Horizons

- **V2: Chrome Extension:** Automatically shows a green or red trust badge in the browser toolbar while shopping on any website.
- **V3: Community Review Voting:** Allow verified shoppers to report order delivery status and dispute outcomes.
- **V4: B2B Merchant Badge:** Provide legitimate small e-commerce stores with an embeddable trust badge widget for their checkout pages.
