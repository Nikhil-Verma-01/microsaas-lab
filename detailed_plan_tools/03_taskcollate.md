# VISION.md: TaskCollate

> **Tagline:** Multi-Project Kanban Card Sub-Task Collator & Daily Action Agenda  
> **Target Audience:** Freelancers, solo agency operators, consultants handling 3–10 active client projects  
> **Status:** Stage 1 Product Specification & Architecture Blueprint  
> **Repository Role:** Single Source of Truth (`VISION.md`) for Solo Developer Execution

---

## 1. Executive Summary & Core Philosophy

**TaskCollate** solves the single biggest flaw of visual Kanban boards for solo workers: **subtask fragmentation**.

When freelancers manage multiple client projects on Trello or Notion, actionable checklist items are trapped inside individual cards on different boards. To know what needs to be done today, the freelancer must open dozens of cards across multiple boards, copy-paste tasks into a notepad, or risk missing critical deadlines.

TaskCollate introduces a **Dual-Layer Workspace**:
1. **Macro Kanban Layer:** Visual columns representing project phases (Backlog, In Progress, Review, Shipped).
2. **Aggregated Action Agenda:** A persistent, 1-click slide-out drawer that automatically aggregates, sorts, and centralizes every subtask due today across all active project boards into a single master checklist.
3. **Passive Income & Micro-SaaS Model:** A generous free web tool monetized with Google AdSense, paired with a high-conversion **$5/month or $29 lifetime license** for multi-device cloud sync and Google Calendar integration.

---

## 2. Problem Statement & Real-World Validation

### The Core Friction
Freelancers love Kanban for high-level project visibility, but hate executing from it daily. Individual client deliverables contain granular steps (e.g., *"Send draft to Sarah"*, *"Update DNS record"*, *"Send invoice #104"*), but standard Kanban views do not provide a master daily to-do view of subtasks across multiple client boards.

### Empirical Evidence & Grounded Demand
This exact problem was voiced directly by solo workers:
> *"I'm a freelance worker, and I tend to work on a few large products, which I manage solely. Within these projects, I can have multiple tasks. I'm looking for something that is essentially a Kanban board... The functionality that I'm struggling to find, is to have a to-do list in each card, that will then collate, so that I have a full view of tasks outstanding by the day. Is there anything like this already out there?"*  
> **Source:** Reddit `r/productivity` & `r/freelance`

### Why Existing Alternatives Fail
- **Trello:** Subtasks are buried inside cards; there is no native global checklist aggregating subtasks across multiple boards without paid third-party Butler power-ups.
- **Asana / Jira:** Bloated enterprise project management software designed for large engineering teams with mandatory sprint ceremonies, confusing UI, and high subscription fees.
- **Notion:** Requires building complex relational databases with rollups, formulas, and custom filters that break easily on mobile and load sluggishly.

---

## 3. The Unfair Advantage & Differentiated Wedge

### The Differentiated Wedge
**The Reactive Collation Engine.** A local-first, lightning-fast Kanban workspace where every subtask created inside any card automatically feeds into a global reactive index. Clicking "Today's Agenda" provides a clean, single-view daily execution checklist with zero configuration.

```text
[ Trello / Notion ]                        [ TaskCollate ]
  * Subtasks trapped inside closed cards     * Subtasks automatically collated globally
  * Must check 10 boards daily               * 1-Click "Today's Agenda" across all boards
  * Heavy cloud load times                   * Local-first IndexedDB (instant 0ms latency)
  * Expensive team-based pricing             * Free web tool + $5/mo or $29 lifetime sync
```

---

## 4. End-to-End User Experience & Wireframe Flow

### The 4-Step User Journey
1. **Multi-Board Overview:** The user creates multiple project boards (e.g. `Client Alpha Redesign`, `Client Beta App`, `Personal Tax & Admin`).
2. **Card & Checklist Creation:** Cards represent deliverables. Inside each card, the user adds subtasks with due dates (e.g. `[ ] Export final SVG icons - Due Today`, `[ ] Review staging deploy - Due Tomorrow`).
3. **The Slide-Out "Today's Agenda":**
   - A single hotkey (`Cmd+K` or clicking the glowing top bar) slides open the daily checklist.
   - Subtasks are automatically grouped by project with clear priority tags.
   - Overdue tasks are highlighted at the top.
4. **Bi-Directional Sync:** Checking off an item in the Agenda instantly updates the status inside the underlying Kanban card, increments the project progress bar, and triggers a subtle celebratory audio chime.

---

## 5. Technical Architecture & Tech Stack

### Recommended Stack
- **Frontend Framework:** React + Vite or Next.js with TypeScript.
- **Kanban Drag-and-Drop:** `dnd-kit` (accessible, smooth, mobile-friendly drag interactions).
- **State Management:** Zustand (reactive stores for boards, cards, and collated subtask indices).
- **Storage:** Dexie.js (IndexedDB local-first storage for instant 0ms offline capability).
- **Sync Backend (Optional):** Supabase (PostgreSQL with Row Level Security) for paid cloud sync.
- **Hosting:** Vercel or Cloudflare Pages ($0 cost).

### Architectural Diagram
```mermaid
flowchart TD
    Board1["Project Board A (Cards + Checklists)"] --> Indexer["Reactive Subtask Aggregator"]
    Board2["Project Board B (Cards + Checklists)"] --> Indexer
    Board3["Project Board C (Cards + Checklists)"] --> Indexer
    Indexer --> Agenda["Consolidated 'Today's Agenda' View"]
    Agenda --> UI["Interactive Daily Checklist"]
    UI -.-> DB["Dexie.js (IndexedDB Local-First)"]
    UI -.-> Cloud["Supabase Cloud Sync (Pro Tier)"]
```

---

## 6. Two-Week Solo MVP Implementation Roadmap

- **Days 1–3: Local-First Kanban Data Architecture**  
  Implement the Dexie.js database schema for boards, columns, cards, and subtasks. Build smooth drag-and-drop column and card ordering with `dnd-kit`.

- **Days 4–7: The Collation Engine & Today's Agenda Drawer**  
  Create reactive query subscriber that pulls all subtasks due today or earlier across all boards. Design the slide-out Today's Focus drawer with keyboard shortcuts (`Cmd+K`).

- **Days 8–10: Import/Export & Print Layout**  
  Add 1-click JSON import from Trello and Todoist. Build a clean, minimalist print/PDF daily agenda stylesheet for users who prefer paper checklists.

- **Days 11–14: AdSense Banners & Stripe Checkout**  
  Integrate Google AdSense display units on sidebar panels. Configure Stripe checkout for the $5/month or $29 lifetime Cloud Sync license.

---

## 7. SEO, Distribution & Organic Growth Playbook

### High-Intent Search Keywords
- `kanban board with daily task aggregation view`
- `collate trello cards into daily to do list`
- `freelance kanban daily checklist app`
- `multi project task collator online`
- `best kanban for solo freelancers with subtasks`

### Organic Content Marketing Strategy
- Publish targeted comparison articles:
  - *"Why Trello Fails for Freelancers Managing Multiple Clients"*
  - *"How to Collate Subtasks Across Multiple Projects Into One Daily View"*
  - *"The Ideal Daily Workflow for Solo Consultants"*

### Community Launch Playbook
- **Reddit (`r/freelance`, `r/productivity`, `r/webdev`, `r/smallbusiness`):** Share an interactive demo: *"I built a lightweight, free Kanban tool that finally pulls all your subtasks from different boards into one daily checklist."*
- **Product Hunt:** Emphasize the solo operator focus: *"Stop opening 20 Trello cards every morning. See all your client subtasks in one place."*

---

## 8. Monetization Blueprint & Passive Income Model

### Monetization Channels
1. **Google AdSense Display Ads:** Banner units placed below the Kanban board and in the sidebar of free accounts.
2. **Pro Cloud Sync ($5/month or $29 lifetime):** Unlocks multi-device cloud synchronization, Google Calendar two-way sync, and automatic Slack status updates.

### Projected Passive Revenue Milestones
- **10,000 monthly visits:** ~$150 AdSense + $450 Pro subscriptions = **$600/month**
- **50,000 monthly visits:** ~$750 AdSense + $2,500 Pro subscriptions = **$3,250/month**
- **200,000 monthly visits:** ~$3,000 AdSense + $10,000 Pro subscriptions = **$13,000/month**

---

## 9. Long-Term Evolution & Post-Launch Horizons

- **V2: Google Calendar Time-Blocking:** Drag items directly from Today's Agenda onto a Google Calendar day view.
- **V3: Official Chrome Extension:** Highlight text in Gmail/Slack and click "Add Subtask to Project X".
- **V4: Client Portal View:** Generate a read-only progress link to share with individual clients without revealing other projects.
