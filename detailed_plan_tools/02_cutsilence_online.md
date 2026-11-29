# VISION.md: CutSilence.online

> **Tagline:** Zero-Latency In-Browser Audio & Video Dead-Air & Silence Remover  
> **Target Audience:** Video editors, YouTubers, podcasters, course instructors, webinar creators  
> **Status:** Stage 1 Product Specification & Architecture Blueprint  
> **Repository Role:** Single Source of Truth (`VISION.md`) for Solo Developer Execution

---

## 1. Executive Summary & Core Philosophy

**CutSilence.online** is a client-side web utility that automatically detects and eliminates silent pauses, breath gaps, and dead air from raw video and audio recordings in seconds.

Traditional video editing tools require manual slicing with a razor blade tool or uploading gigantic 5GB video files to slow cloud rendering servers that charge high recurring subscriptions. CutSilence.online solves this by executing **100% in-browser via WebAudio and WebAssembly (FFmpeg.wasm)**:
1. **Zero Upload Bandwidth:** Media never leaves the user's computer. Processing happens at native machine speed.
2. **Native Video Editor Compatibility:** Rather than forcing users to use a clunky web timeline, it exports standard timeline sequence files (Apple FCPXML and EDL) that open directly in **Adobe Premiere Pro, DaVinci Resolve, and Final Cut Pro** with all cuts pre-made.
3. **Passive Income Engine:** High session dwell time drives exceptional Google AdSense viewability metrics, backed by a high-converting **$19 one-time lifetime license** for direct in-browser MP4 export.

---

## 2. Problem Statement & Real-World Validation

### The Core Friction
Talking-head videos, remote interviews, and podcast recordings contain hundreds of natural pauses, hesitations, and micro-silences. Manually scanning the audio waveform in a video editor to cut out these 1-to-3 second gaps takes between 30 and 90 minutes for a single 30-minute recording.

### Empirical Evidence & Grounded Demand
This exact workflow bottleneck is frequently reported by content creators:
> *"Is there a tool for cutting silent parts? Video creators spend significant time manually identifying and removing silent gaps or pauses from their footage... If I can have an app do this instead of paying a human to do it, it would be much more efficient."*  
> **Source:** Reddit `r/VideoEditing` & `r/podcasts`

### Why Existing Alternatives Fail
- **Desktop Plugins (Recut, TimeBolt):** Require $100 to $150+ upfront licenses, have complex license activations, and lack lightweight browser convenience.
- **Cloud SaaS Editors (Gling, Podcastle):** Require uploading multi-gigabyte video files over home broadband, take 10+ minutes to queue and render in the cloud, and lock exports behind $20/month subscriptions.
- **Native Editor Features:** Premiere Pro's 'Text-Based Editing' and DaVinci Resolve's 'Silence Detection' are hidden behind complex nested menus, require studio-tier hardware, and often chop off syllable endings.

---

## 3. The Unfair Advantage & Differentiated Wedge

### The Differentiated Wedge
**In-Browser Zero-Upload Waveform Processing.** Because it utilizes the browser's native WebAudio API and WebAssembly, users can drop a 4GB 4K video file onto the web page, scan the audio in 5 seconds, preview the cuts instantly, and download a Premiere/Resolve timeline XML file without waiting for a single byte to upload to a remote server.

```text
[ Cloud SaaS Video Editors ]             [ CutSilence.online ]
  * Upload 4GB file (15-30 mins wait)      * 0s upload: processes locally in-browser
  * Cloud server queue rendering           * Instant WebAudio waveform scanning
  * $20-$30/month recurring fee            * Free XML export + $19 Lifetime Pro
  * Privacy risk (video uploaded to cloud) * 100% private: media never leaves browser
```

---

## 4. End-to-End User Experience & Wireframe Flow

### The 4-Step User Journey
1. **Media Drag & Drop:** User drops an audio or video file (MP4, MOV, MP3, WAV, M4A) directly into the browser drop zone.
2. **Instant Waveform Analysis:** The browser's `AudioContext` decodes the audio track and renders an interactive waveform in < 5 seconds.
3. **Silence Parameter Controls:**
   - **Threshold Slider (dB):** Set silence cutoff level (default: `-32 dB`).
   - **Minimum Silence Duration (ms):** Minimum pause length to cut (default: `400 ms`).
   - **Padding / Cushion (ms):** Preserves natural speech cadence before and after cuts (default: `100 ms`) so words are never clipped.
4. **Interactive Preview & 1-Click Export:**
   - A built-in video player plays back the footage, automatically skipping highlighted red silent zones in real time.
   - **Export Button:** 1-click download of `timeline_cut.xml` (Premiere Pro / DaVinci Resolve) or direct MP3/WAV download.

---

## 5. Technical Architecture & Tech Stack

### Recommended Stack
- **Frontend Framework:** React or SvelteKit + Vite.
- **Audio Analysis Engine:** Native WebAudio API (`OfflineAudioContext` for fast-than-realtime RMS decibel scanning).
- **Waveform Canvas:** Wavesurfer.js with custom Regions plugin to highlight silent zones in red.
- **Timeline File Generator:** Custom XML builder generating Apple Final Cut Pro XML (FCPXML 1.8) and standard CMX3600 EDL files.
- **Optional Video Transcoder:** FFmpeg.wasm (runs in WebAssembly with multi-threading web workers).
- **Hosting:** Cloudflare Pages (Static edge deployment, $0 bandwidth costs).

### Architectural Diagram
```mermaid
flowchart TD
    Video["Local Video/Audio File"] --> WebAudio["In-Browser WebAudio Decoder"]
    WebAudio --> RMS["Decibel RMS Analysis Engine"]
    RMS --> Regions["Silence Interval Classifier"]
    Regions --> UI["Wavesurfer.js Waveform UI"]
    UI --> XML["XML / EDL Timeline Exporter"]
    UI -.-> Ads["Google AdSense Video & Display Units"]
    UI -.-> Pro["$19 Lifetime License (LemonSqueezy)"]
```

---

## 6. Two-Week Solo MVP Implementation Roadmap

- **Days 1–3: WebAudio Decibel Scanner**  
  Implement `OfflineAudioContext` audio stream reader. Build the RMS sliding-window decibel detection algorithm that flags start and end timestamps of silence gaps below user threshold.

- **Days 4–7: Interactive Waveform Player & Controls**  
  Integrate Wavesurfer.js. Render visual red overlays over detected silent periods. Build playback engine that jumps the playhead over silent zones during preview.

- **Days 8–10: XML & EDL Sequence Exporters**  
  Implement clean FCPXML and EDL export generators tested and validated across Adobe Premiere Pro and DaVinci Resolve timelines.

- **Days 11–14: AdSense, Lifetime Pro Checkout & Launch**  
  Configure Google AdSense banner placements. Add LemonSqueezy / Stripe modal for $19 lifetime license unlocking direct in-browser MP4 video rendering. Deploy to production.

---

## 7. SEO, Distribution & Organic Growth Playbook

### High-Intent Search Keywords
- `automatic silence remover for video editing`
- `remove silence from audio online free`
- `cut dead air da vinci resolve xml generator`
- `auto cut silent parts video premiere pro`
- `remove pauses from podcast recording online`

### Content & Programmatic SEO Strategy
- Create dedicated tutorial pages:
  - `/how-to-remove-silence-premiere-pro`
  - `/cut-dead-air-davinci-resolve-free`
  - `/best-silence-remover-for-podcast-audio`
- Embed short 15-second YouTube Shorts / TikTok videos showing the exact drag-and-drop waveform cut.

### Community Launch Playbook
- **Reddit (`r/VideoEditing`, `r/premiere`, `r/davinciresolve`, `r/podcasting`):** Share a free link: *"I built a free tool that runs 100% in your browser to detect silence and export a cut timeline XML for Premiere/Resolve without uploading your video."*
- **YouTube Creator Communities:** Offer free lifetime licenses to YouTube educators in exchange for a review in their workflow tutorials.

---

## 8. Monetization Blueprint & Passive Income Model

### Monetization Channels
1. **Google AdSense Display Ads:** Video editing tools have high average session times (10–25 minutes per session), producing exceptional viewability and refresh impressions.
2. **$19 Lifetime Pro License:** Free users get unlimited XML/EDL timeline exports. The $19 Pro unlock allows direct in-browser video rendering and batch file processing.

### Projected Passive Revenue Milestones
- **10,000 monthly visits:** ~$200 AdSense + $570 licenses (30 sales @ $19) = **$770/month**
- **50,000 monthly visits:** ~$1,000 AdSense + $2,850 licenses (150 sales) = **$3,850/month**
- **200,000 monthly visits:** ~$4,000 AdSense + $11,400 licenses (600 sales) = **$15,400/month**

---

## 9. Long-Term Evolution & Post-Launch Horizons

- **V2: Filler Word Removal:** Use lightweight WebAssembly Whisper models to detect and cut "um", "uh", "like", and "you know".
- **V3: OBS Studio Live Recorder Integration:** Auto-generate cut XML files immediately upon stopping an OBS recording session.
- **V4: Multi-Track Podcast Sync:** Align and silence-gate two separate microphone tracks simultaneously.
