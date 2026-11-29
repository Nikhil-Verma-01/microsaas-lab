# VISION.md: QuickMap.online

> **Tagline:** Instant Zero-Signup Keyboard-Driven Mind Mapping & Visual Brainstorming Canvas  
> **Target Audience:** Brainstormers, educators, students, product managers, writers, solo founders  
> **Status:** Stage 1 Product Specification & Architecture Blueprint  
> **Repository Role:** Single Source of Truth (`VISION.md`) for Solo Developer Execution

---

## 1. Executive Summary & Core Philosophy

**QuickMap.online** restores the lost simplicity of digital brainstorming: **an instant, keyboard-first mind map canvas that opens in 200 milliseconds with zero logins, zero signups, and zero subscription paywalls.**

Over the past decade, every major mind-mapping tool (Miro, Mural, MindMeister, Whimsical) transformed into heavy enterprise collaboration platforms. Today, when a user has a sudden thought and just wants to sketch a quick idea tree, they are confronted with Google OAuth signups, team workspace onboarding wizards, 3-board free limits, and bloated UIs that take 8 seconds to load.

QuickMap strips all friction away:
1. **Zero-Friction Entry:** The moment you visit the URL, you are already editing a central node.
2. **Lightning-Fast Keyboard Navigation:** Press `Tab` for a child node, `Enter` for a sibling node, and type. The tree automatically balances and animates in real time.
3. **Local-First & Client-Side Privacy:** All maps persist in browser `localStorage`. No data leaves the user's machine unless they choose to export or share.

---

## 2. Problem Statement & Real-World Validation

### The Core Friction
Creative ideas are fleeting. When inspiration strikes, forcing a user to sign up, verify their email, and configure a team workspace introduces psychological friction that destroys the creative flow.

### Empirical Evidence & Grounded Demand
Users constantly search for lightweight, non-corporate alternatives:
> *"Best Mind Mapping website? I just want a simple, dedicated, easy-to-use web tool for visual brainstorming. Miro and Mural are way too bloated and force you to create an account and invite team members just to draw 5 boxes. Is there an instant mind map tool that just works in the browser?"*  
> **Source:** Reddit `r/productivity` & `r/software` (Evidence ID: `web:22eb8fcb7c4273aa`)

### Why Existing Alternatives Fail
- **Miro / Mural / Whimsical:** Built for enterprise sales. Heavy JavaScript bundles (15MB+), mandatory authentication, and restrictive limits on free boards.
- **Traditional Diagramming Tools (Draw.io, Lucidchart):** Built for formal engineering flowcharts and UML diagrams, requiring manual dragging, line connecting, and coordinate alignment rather than automatic mind map trees.
- **Desktop Software (XMind, FreeMind):** Require native operating system installations and license keys, unavailable when working across quick mobile or temporary browser sessions.

---

## 3. The Unfair Advantage & Differentiated Wedge

### The Differentiated Wedge
**Pure Speed, 100% Keyboard-Driven Workflow, and Zero-Friction Utility.**
QuickMap operates at the speed of thought. You never need to touch the mouse:
- `Tab`: Create Child
- `Enter`: Create Sibling
- `Backspace`: Delete Node
- `Arrow Keys`: Navigate Tree
- `Space`: Expand / Collapse Sub-tree

```text
[ Enterprise Tools (Miro/Mural) ]             [ QuickMap.online ]
  * Mandatory email signup & team setup         * Zero signup; starts immediately on page load
  * 15MB bundle; 5-10s load time                * <100KB lightweight canvas; loads in 200ms
  * Clunky drag-and-drop connectors             * Pure keyboard flow (Tab = child, Enter = sibling)
  * Restrictive 3-board paywall                 * Unlimited local maps saved in browser
```

---

## 4. End-to-End User Experience & Wireframe Flow

### The 4-Step User Journey
1. **Instant Landing:**
   - User types `quickmap.online` into address bar.
   - Screen renders a clean, focused canvas with a single glowing node: *"My Core Idea"*.
2. **Keyboard Brainstorming Flow:**
   - User presses `Tab`, types *"Market Research"*, presses `Enter`, types *"User Interviews"*, presses `Tab`, types *"Survey 50 people"*.
   - Dynamic D3.js tree algorithm smoothly calculates elastic node positions without overlapping.
3. **Visual Styling & Themes:**
   - 1-Click palette switcher (Minimalist Dark, Pastel Clean, Cyberpunk, Forest Calm).
   - Instant node color-coding and icon tagging.
4. **1-Click Export:**
   - Instant export options:
     - **Download High-Res PNG** (Free)
     - **Export to Markdown Outline** (Free)
     - **Vector SVG & PDF Presentation Deck** (Pro / $5 unlock)
     - **Generate Shareable Read-Only Web Link**

---

## 5. Technical Architecture & Tech Stack

### Recommended Stack
- **Frontend Framework:** Vanilla React / Svelte / Next.js with TailwindCSS.
- **Canvas / Layout Engine:** HTML5 Canvas or SVG powered by `d3-hierarchy` (Tree layout algorithm) or `Rough.js` for hand-drawn aesthetic mode.
- **Storage:** Browser `IndexedDB` / `localStorage` for offline persistence; optional Supabase sync for shareable read-only URLs.
- **Export Utility:** `html-to-image` / Canvas Blob export.
- **Hosting:** Cloudflare Pages or Vercel Edge (static asset hosting with <50ms TTFB worldwide).

### Architectural Diagram
```mermaid
flowchart TD
    Visit["Visit quickmap.online (No Login)"] --> Canvas["Interactive D3 SVG/Canvas"]
    Canvas --> Keyboard["Keyboard Engine (Tab/Enter/Arrows)"]
    Keyboard --> Layout["D3-Hierarchy Auto-Balancing Layout"]
    Layout --> LocalStore["Local Storage / IndexedDB Cache"]
    Layout --> PNG["Free PNG / Markdown Export"]
    Layout --> SVG["Pro Vector SVG / PDF Deck Export"]
    PNG -.-> AdSense["AdSense Display Banner (Passive)"]
    SVG -.-> Stripe["$5 Lifetime Pro Exporter (Stripe)"]
```

---

## 6. Two-Week Solo MVP Implementation Roadmap

- **Days 1–3: Canvas Tree Engine & Keyboard Shortcuts**  
  Implement `d3-hierarchy` tree layout rendering onto SVG. Wire up keyboard listeners (`Tab`, `Enter`, `Delete`, `Arrows`) with instant node focus.

- **Days 4–7: Auto-Layout Physics & Pan/Zoom Controls**  
  Add smooth canvas panning and zooming (mouse wheel & pinch-to-zoom). Implement collapsible branches (`click to fold/unfold children`).

- **Days 8–10: Theming, Color Palettes & Markdown Import/Export**  
  Add 6 aesthetic themes. Build bidirectional Markdown parser (paste markdown outline -> turns into mind map, and vice-versa).

- **Days 11–14: AdSense Placements, SVG Exporter & Production Launch**  
  Add unintrusive sidebar AdSense placement. Setup Stripe checkout for $5 Pro lifetime license (SVG, PDF, presentation mode). Launch on Hacker News and Reddit.

---

## 7. SEO, Distribution & Organic Growth Playbook

### High-Intent Search Keywords
- `free mind mapping website no login`
- `instant online mind map tool`
- `simple visual brainstorming tool free`
- `keyboard mind map maker online`
- `turn markdown outline into mind map free`

### Organic Content Marketing Strategy
- Target productivity enthusiasts, students, and writers:
  - *"Why You Should Stop Using Miro for Personal Brainstorming"*
  - *"How to Mind Map at the Speed of Thought Using Keyboard Shortcuts"*
  - *"The Top 5 Frictionless Whiteboards with No Signup in 2026"*

### Community Launch Playbook
- **Hacker News ("Show HN"):** *"Show HN: QuickMap – An instant, keyboard-driven mind map with no signup and zero tracking."* (Hacker News loves lightweight, no-login utilities).
- **Reddit (`r/productivity`, `r/studyips`, `r/writing`):** Share as a free zero-friction tool for outlining essays, books, and lecture notes.

---

## 8. Monetization Blueprint & Passive Income Model

### Monetization Channels
1. **AdSense & Programmatic Display Banners (High RPM):**
   - Users spend an average of 15–30 minutes actively brainstorming on the canvas. High dwell time and viewability yield **$12–$25 RPMs** on productivity keywords.
2. **Micro-Transaction Lifetime Unlock ($5 one-time):**
   - Unlocks vector SVG export, print-ready PDF export, custom branding watermarks, and presentation slide-deck mode.
3. **Affiliate Links:** Contextual suggestions for productivity hardware, tablets, and advanced PKM tools.

### Projected Passive Revenue Milestones
- **20,000 monthly visitors (AdSense + $5 unlocks):** **$650/month**
- **100,000 monthly visitors:** **$3,200/month**
- **500,000 monthly visitors:** **$16,000/month**

---

## 9. Long-Term Evolution & Post-Launch Horizons

- **V2: AI Mind Map Expander:** Press `Space + AI` on any node to automatically suggest 5 intelligent sub-topics or research angles.
- **V3: P2P Real-Time Collaboration:** Instant WebRTC peer-to-peer room sharing via URL hash without central server storage.
- **V4: Obsidian & Notion Sync:** 1-Click push mind map visual snapshot into user's personal knowledge vaults.

---

## 10. Developer Execution Checklist

- [ ] Create ultra-lean Next.js or Vite static frontend bundle (<100KB gzipped).
- [ ] Implement `d3-hierarchy` radial and tidy-tree layout algorithms.
- [ ] Connect robust keyboard event dispatchers with zero input lag.
- [ ] Implement local-storage autosave with multi-map switcher drawer.
- [ ] Build PNG and SVG canvas exporter using `html-to-image`.
- [ ] Place responsive Google AdSense unit in bottom-right sidebar.
- [ ] Deploy to Cloudflare Pages / Vercel with global CDN caching.
