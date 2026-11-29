# VISION.md: TimeBlocker.site

> **Tagline:** Tactile, Zero-Login Visual Hourly Task & Day Schedule Grid  
> **Target Audience:** University students, visual thinkers, ADHD professionals, remote workers  
> **Status:** Stage 1 Product Specification & Architecture Blueprint  
> **Repository Role:** Single Source of Truth (`VISION.md`) for Solo Developer Execution

---

## 1. Executive Summary & Core Philosophy

**TimeBlocker.site** is an instant, tactile, in-browser daily planner built on a single premise: **calendar software should feel like a sketchpad, not a corporate spreadsheet.**

Standard calendar tools (Google Calendar, Outlook) treat every single time entry as a formal meeting invitation requiring start times, end times, video links, and modal popup confirmations. For individuals with ADHD, visual thinkers, or students trying to block out study hours, this creates severe cognitive friction.

TimeBlocker.site delivers an **instant, zero-account interactive time canvas**:
1. **Zero Registration Barrier:** Users land on the page and can immediately click, drag, and block out their hours without logging in or signing up.
2. **Tactile Drag-and-Drop:** Intuitive 15-minute grid snapping, pastel color-coding, and one-click "Schedule Slip" buttons (+15m / +30m).
3. **Passive Income via Sustained Dwell Time:** Users keep the planner open on their second screen throughout the entire 8-hour workday, generating high-viewability Google AdSense impressions, supplemented by **$5 aesthetic printable template packs**.

---

## 2. Problem Statement & Real-World Validation

### The Core Friction
Time-blocking is scientifically proven to reduce procrastination and context switching. However, existing digital time-blocking tools are either bloated corporate calendar apps or expensive enterprise SaaS platforms that require complex setup.

### Empirical Evidence & Grounded Demand
Students and remote workers repeatedly ask for a lightweight, visual scheduling grid:
> *"Students struggle to find a simple, free, visual interface that breaks down their day into specific hourly slots for task planning."*  
> **Source:** Reddit `r/productivity` & `r/GetStudying`

### Why Existing Alternatives Fail
- **Google Calendar / Outlook:** Clunky pop-up dialogs for every small task; uninspiring corporate design that feels like work rather than personal productivity.
- **Motion / Sunsama:** High-end AI calendars costing $20 to $34/month with steep learning curves that most students and solo workers cannot justify.
- **Paper Planners:** Aesthetic and tactile, but impossible to adjust when a morning task runs 45 minutes late, ruining the rest of the day's layout.

---

## 3. The Unfair Advantage & Differentiated Wedge

### The Differentiated Wedge
**Zero-Login Tactile Immediacy.** The user visits TimeBlocker.site and within 2 seconds is dragging blocks onto today's grid. Changes automatically persist to browser local-storage.

```text
[ Google Calendar / Sunsama ]             [ TimeBlocker.site ]
  * Mandatory Google/SSO login              * 0-second entry, zero account required
  * Rigid meeting invite modals             * Fluid click-and-drag block canvas
  * Expensive subscription ($20+/mo)       * Free in-browser tool
  * Schedule slip breaks day               * 1-Click "Push all blocks +30m" button
```

---

## 4. End-to-End User Experience & Wireframe Flow

### The 4-Step User Journey
1. **Instant Interactive Canvas:** Page opens directly to today's 6:00 AM – 11:00 PM timeline. Current local time is indicated with a clean red horizontal tracker line.
2. **Click & Drag Blocking:**
   - User clicks 9:00 AM and drags down to 11:00 AM -> types *"Deep Work: Write Research Report"*.
   - Chooses a pastel tag (Deep Focus, Lecture, Workout, Admin, Break).
   - Optional sub-checklists inside the block.
3. **Dynamic Day Adjustments:**
   - If a morning lecture runs 30 minutes late, clicking **"Slip Schedule (+30m)"** automatically shifts all downstream blocks down the grid without manual dragging.
   - Built-in floating **Pomodoro Timer** syncs with the active time block.
4. **1-Click Export:** Download as a beautiful, high-resolution aesthetic PDF or PNG schedule to print or set as tablet wallpaper.

---

## 5. Technical Architecture & Tech Stack

### Recommended Stack
- **Frontend Framework:** React or Vue 3 + Vite.
- **Styling:** TailwindCSS + Lucide Icons + Pastel color tokens.
- **Canvas / Drag Interaction:** Custom CSS Grid + Pointer Events with 15-minute snapping math (lightweight, zero external heavy dependencies).
- **Persistence:** Browser `localStorage` / `IndexedDB` with automated versioning.
- **Export Engine:** `html2canvas` + `jsPDF` for client-side vector/printable export.
- **Hosting:** Cloudflare Pages (100% static, $0 hosting cost).

### Architectural Diagram
```mermaid
flowchart TD
    User["User"] --> Canvas["Interactive 24-Hour Time Grid"]
    Canvas --> DragHandler["15-Min Snap Pointer Engine"]
    DragHandler --> Storage["Browser LocalStorage (Auto-Save)"]
    Canvas --> Timer["Integrated Pomodoro Floating Widget"]
    Canvas --> Exporter["PDF / PNG Printable Exporter"]
    Canvas -.-> Ads["Sticky Sidebar Google AdSense Units"]
    Canvas -.-> Gumroad["$5 Aesthetic Digital Planner Packs"]
```

---

## 6. Two-Week Solo MVP Implementation Roadmap

- **Days 1–3: The Responsive Time Grid**  
  Build the 24-hour vertical timeline grid. Implement pointer event listeners for click-drag creation, height resizing, and 15/30-minute snapping calculations.

- **Days 4–7: Task Management, Tags & Pomodoro**  
  Add task inline text editing, pastel color palette selector, the "Schedule Slip (+15m/+30m)" shift algorithm, and the floating Pomodoro countdown timer.

- **Days 8–10: High-Resolution PDF & PNG Exporter**  
  Implement client-side PDF and PNG export styling formatted perfectly for 8.5x11 printable paper and iPad/tablet planner dimensions.

- **Days 11–14: AdSense Optimization & Launch**  
  Embed sticky sidebar AdSense ad units (engineered for multi-hour open tab viewability). Add digital template store modal. Deploy to production.

---

## 7. SEO, Distribution & Organic Growth Playbook

### High-Intent Search Keywords
- `free online hourly day planner grid`
- `visual time blocking tool no login`
- `daily schedule grid maker online free`
- `hourly daily planner drag and drop web`
- `printable aesthetic time block schedule`

### Organic Content Marketing Strategy
- Target university students and study communities:
  - *"How to Time-Block Your Day for College Exams"*
  - *"The Ideal Daily Schedule for ADHD Professionals"*
  - *"Why Traditional Calendars Fail for Daily Task Management"*

### Community Launch Playbook
- **Reddit (`r/productivity`, `r/GetStudying`, `r/ADHD`, `r/Notion`):** Share an aesthetic GIF demo: *"I got tired of Google Calendar modals so I built a free, zero-login hourly grid planner where you can just drag blocks and shift your schedule."*
- **TikTok & Pinterest:** Create 15-second satisfying time-lapse videos showing daily schedule setup using pastel color palettes.

---

## 8. Monetization Blueprint & Passive Income Model

### Monetization Channels
1. **Google AdSense Display Ads:** Users keep this tab open all day on a side monitor. This generates **extended ad viewability sessions (1–4+ hours)**, commanding premium viewable CPMs.
2. **$5 Printable Planner & Template Bundles:** Aesthetic digital sticker packs, printable PDF stationery, and iPad GoodNotes templates sold via Gumroad / Stripe.

### Projected Passive Revenue Milestones
- **15,000 monthly visits:** ~$350 AdSense + $300 template sales = **$650/month**
- **75,000 monthly visits:** ~$1,800 AdSense + $1,500 template sales = **$3,300/month**
- **300,000 monthly visits:** ~$7,500 AdSense + $6,000 template sales = **$13,500/month**

---

## 9. Long-Term Evolution & Post-Launch Horizons

- **V2: Google Calendar Import/Export:** Two-way `.ics` file support to pull external meetings onto the grid.
- **V3: Ambient Soundscapes:** Built-in background focus sounds (rain, coffee shop, white noise) alongside the Pomodoro timer.
- **V4: Multi-Day Weekly Planner:** Horizontal multi-day view for weekly meal prep, workout routines, and study blocks.
