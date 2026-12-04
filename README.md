<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.png">
    <img alt="BLRX Studio — Evidence-First Video Skills for Antigravity" src="./assets/banner-dark.png" width="100%">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/logo-light.svg">
    <img alt="BLRX Studio Logo" src="./assets/logo-dark.svg" width="56">
  </picture>
</p>

<h1 align="center">BLRX Studio — Antigravity Video Production Skills</h1>

<p align="center">
  <strong>An evidence-first, free-only video creation and editing skill suite for Google Antigravity.</strong>
</p>

<p align="center">
  <code>License: MIT</code> ·
  <code>OS: Windows Tested</code> ·
  <code>Platform: Antigravity Skills</code> ·
  <code>Policy: Free-Only</code> ·
  <code>Python 3.11+</code> ·
  <code>FFmpeg 9.0.2</code> ·
  <code>Remotion 4.x</code> ·
  <code>Release: v1.0.1</code>
</p>

> *Disclaimer: This is an unofficial community project and is not affiliated with, endorsed by, or sponsored by Google or any tool vendor.*

---

## What It Is & Who It Is For

BLRX Studio packages a structured, router-first video production workflow into **`11` modular Antigravity skills**, **`6` project templates**, and an always-on ruleset. It is built for solo creators, technical educators, and small teams (up to `3` people for Remotion free-licence eligibility) who want AI coding agents to plan, research, assemble, and quality-check real videos locally without paid APIs, fabricated product demos, or silent requirement drift.

---

## The Problem It Solves

General-purpose AI agents routinely fail on real video projects in four predictable ways:
1. **Silently dropping requirements** across long multi-step sessions.
2. **Trusting exit code `0`** instead of inspecting rendered frames, audio loudness, and sync.
3. **Producing uniform, templated "AI-looking" videos** with identical dark cards and long static holds.
4. **Hitting paid walls or leaking work** by reaching for credit-based APIs, unverified stock, or auto-posting connectors.

BLRX Studio counters each failure with numbered **Requirements Locks**, `scene_spec.json` as single source of truth, **Style Profiles** + **anti-"AI-look" gates**, mandatory `ffprobe`/frame/loudness inspection, and strict **free-only** and **never-upload** guardrails.

---

## Features

| | Feature | What It Enforces |
|---|---|---|
| <img src="./assets/icons/router.svg" width="20" height="20" alt=""> | **Intake Router (`blrx-start`)** | Always asks **platform and aspect ratio first**, decides `CREATE` / `EDIT` / `HYBRID`, offers content style + Style Profile look, and locks the brief. |
| <img src="./assets/icons/stages.svg" width="20" height="20" alt=""> | **10 Gated Stages (`0–9` / `E0–E7`)** | Separates initialization, research, direction, assets, audio, graphics, assembly, technical QA, multi-round creative review, and delivery prep. |
| <img src="./assets/icons/lock.svg" width="20" height="20" alt=""> | **Requirements Lock** | Converts user instructions into numbered `R1..Rn` rows (`requirements_lock.md`) checked at every gate so nothing vanishes. |
| <img src="./assets/icons/spec.svg" width="20" height="20" alt=""> | **`scene_spec.json` Source of Truth** | Every scene, narration line, claim ID, visual beat, sound cue, and duration reconciles to one JSON spec. |
| <img src="./assets/icons/evidence.svg" width="20" height="20" alt=""> | **Evidence Before Claim** | Exit code `0` is never proof. Requires `ffprobe` metadata, `ebur128` measurements, and inspected frames before declaring `PASS`. |
| <img src="./assets/icons/claims.svg" width="20" height="20" alt=""> | **Fact-Checking (`claims_register.csv`)** | Primary/official sources first; unverified claims cannot be narrated as fact. |
| <img src="./assets/icons/demo.svg" width="20" height="20" alt=""> | **Real-Demo Rule** | Never fabricates product UIs or benchmark results; uses real software captures, local experiments, or clearly labelled diagrams. |
| <img src="./assets/icons/style.svg" width="20" height="20" alt=""> | **Style Profiles (6 Presets + Reference Match)** | `Editorial Dark`, `Paper Light`, `Neon Night`, `Warm Documentary`, `Pop Sticker`, `Minimal Mono`, custom looks, or local reference matching (technique only, never copying content). |
| <img src="./assets/icons/anti-ai.svg" width="20" height="20" alt=""> | **Anti-"AI-Look" Gates (`M1–M10`, `G1–G10`)** | Prevents consecutive identical layouts, enforces `>= 40 px` text (`>= 56 px` captions), `<= 3 s` visual holds, `~180 px` phone contact sheets, template-tell scans, and `2+` review rounds. |
| <img src="./assets/icons/qa.svg" width="20" height="20" alt=""> | **Technical QA Protocol** | Runs `ffprobe`, `blackdetect`, `freezedetect`, `ebur128`, `astats`, decode checks, contact sheets, and `>= 3` sync spot checks. |
| <img src="./assets/icons/scorecard.svg" width="20" height="20" alt=""> | **100-Point Evidence Scorecard** | Scores Technical (30), Accuracy (20), Creative (30), Brand (10), and Compliance (10) with hard-fail caps (`<= 59`) for missing licences or fabricated demos. |
| <img src="./assets/icons/audio.svg" width="20" height="20" alt=""> | **Audio Workflow** | User voice or verified free TTS, `ffprobe` duration reconciliation, event-mapped SFX, and FFmpeg `sidechaincompress` ducking (`-14 LUFS`). |
| <img src="./assets/icons/captions.svg" width="20" height="20" alt=""> | **Local Whisper Captions** | Extracts `16 kHz` `.wav`, transcribes offline via local `faster-whisper`, proofreads names/numbers, and styles `.srt`/`.ass` inside safe zones. |
| <img src="./assets/icons/free.svg" width="20" height="20" alt=""> | **Free-Only Policy & Licence Proofs** | Rejects paid APIs, credits, trials, `NC`/`ND` assets, and watermarks; saves verbatim licence proofs per asset. |
| <img src="./assets/icons/package.svg" width="20" height="20" alt=""> | **Posting Package (Prep Only)** | Re-verifies official platform specs and AI-disclosure rules; writes captions, hashtags, cover, SRT, alt text, and credits. **Never uploads.** |
| <img src="./assets/icons/backup.svg" width="20" height="20" alt=""> | **Local Backup & Versioning** | Versioned renders (`v01`, `v02`, ...), `SHA256` hashes, and structured `09_archive/<date>/` backups on local storage. |
| <img src="./assets/icons/auto.svg" width="20" height="20" alt=""> | **`AUTO MODE` Support** | Include `AUTO MODE` in a video request to run all stages continuously after brief confirmation while keeping every QA gate and hard stop active. |

---

## How It Works

```mermaid
flowchart TD
  A[User Idea or Footage] --> B[Preflight: Disk Space, Protected Paths, Tools]
  B --> C{Mode?}
  C -->|Idea only| D[CREATE]
  C -->|Footage given| E[EDIT]
  C -->|Both| F[HYBRID]
  C -->|Unclear| Q1[Ask Create vs Edit with Platform Question]
  Q1 --> G
  D --> G[Ask Platform and Ratio FIRST]
  E --> G
  F --> G
  G --> H[Content Style + Step 3b Style Profile]
  H --> I[Brief Confirmation -> requirements_lock.md + style_profile.md]
  I -->|CREATE / HYBRID| J[blrx-create: Stages 0-9]
  I -->|EDIT| K[blrx-edit: Stages E0-E7]
  J --> L[Stage 7-8: Technical QA + 2-Round Review + 100-Pt Scorecard]
  K --> L
  L --> M[Stage 9 / E7: Posting Package + Local Archive]
  M --> N[User Posts Manually]
```

1. **Intake (`blrx-start`):** Silences guesswork by asking platform & ratio first, then content style, Style Profile look, and missing details -> locks `00_admin/requirements_lock.md` and `00_admin/style_profile.md`.
2. **Research & Story (`Stages 1–2`):** Verifies facts into `01_research/claims_register.csv`, generates `6+` honest hooks, builds `02_creative/scene_spec.json`, and checks variety Gate `G1`.
3. **Assets, Audio & Visuals (`Stages 3–5`):** Collects licensed assets, records/synthesizes narration, transcribes with local Whisper, runs the `G2` 3-frame style test, and renders scenes (`draft first`).
4. **Assembly, QA & Multi-Round Review (`Stages 6–8`):** Runs FFmpeg technical diagnostics, `~180 px` phone-size contact sheets (`G8`), fresh-reviewer critique (`3` worst problems with timestamps), and the 100-point scorecard.
5. **Delivery Prep (`Stage 9`):** Compiles `09_posting/posting_package.md` and archives outputs locally. See [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md).

---

## What Is Inside

```text
blrx-studio-antigravity-skills/
├── README.md
├── LICENSE
├── CHANGELOG.md
├── THIRD_PARTY_NOTICES.md
├── rules/
│   └── 00_always_on.md
├── skills/                         # 11 standalone Antigravity skills
│   ├── blrx-start/
│   ├── blrx-create/
│   ├── blrx-edit/
│   ├── blrx-master-system/
│   ├── blrx-style-profiles/
│   ├── blrx-qa-scorecard/
│   ├── blrx-audio/
│   ├── blrx-visuals/
│   ├── blrx-free-resources/
│   ├── blrx-story-direction/
│   └── blrx-posting-package/
├── templates/                      # 6 project artifact templates
├── docs/                           # 9 documentation guides
├── examples/qr-code-scratch-reel/  # Text-only case study
├── assets/                         # Original SVG/PNG artwork & icons
├── tools/                          # validate.py & make_assets.py
└── .github/                        # Issue/PR templates & validate.yml CI
```

### Skill Catalogue (`11` Skills)

| Skill | Slash Command | Stage(s) | Purpose | Primary Outputs |
|---|---|---|---|---|
| `blrx-start` | `/blrx-start` | Intake | Router: platform/ratio first, mode, style, Style Profile, brief | `requirements_lock.md`, `style_profile.md` |
| `blrx-create` | `/blrx-create` | `0–9` | Full create/hybrid production pipeline | `scene_spec.json`, draft/final `.mp4` |
| `blrx-edit` | `/blrx-edit` | `E0–E7` | Edit existing user footage (originals read-only) | `analysis_report.md`, `scene_spec.json`, `.mp4` |
| `blrx-master-system` | `/blrx-master-system` | All | Authority order, 14 rules, failure playbook | `deviation_log.md`, `production_log.md` |
| `blrx-style-profiles` | `/blrx-style-profiles` | Intake, `2`, `5` | 6 presets, custom look, reference-video matching | `00_admin/style_profile.md` |
| `blrx-qa-scorecard` | `/blrx-qa-scorecard` | `6–8`, `E6–E7` | FFmpeg QA, `G1–G10` gates, 100-pt scorecard | `review-log.md`, `scorecard_100pt.md` |
| `blrx-audio` | `/blrx-audio` | `4`, `E4` | Voice, Whisper timing, music, SFX, `-14 LUFS` mix | `mix.wav`, `.srt`/`.ass` |
| `blrx-visuals` | `/blrx-visuals` | `3`, `5`, `E5` | Graphics, safe areas, Canva free limits | Scene stills, `.mp4` overlays |
| `blrx-free-resources` | `/blrx-free-resources` | `0`, `3`, `9` | Free-only gate, licence proofs, 200/300 MB gate | `asset_manifest.csv`, `licences/*` |
| `blrx-story-direction` | `/blrx-story-direction` | `2`, `3`, `5`, `6`, `8` | Story skeleton, direction formula, assets/draft first | `storyboard.md`, pre-post checks |
| `blrx-posting-package` | `/blrx-posting-package` | `9`, `E7` | Platform spec checks, credits, SHA256, backup | `posting_package.md`, `09_archive/` |

---

## Requirements & Verified vs Untested Table

**Windows** is the tested platform. **macOS and Linux are untested.** Only components exercised in real smoke tests are marked `VERIFIED`.

| Component | Status | Evidence / Notes |
|---|---|---|
| **FFmpeg & FFprobe (`9.0.2`)** | **VERIFIED** (Windows) | Verified `1080x1920` H.264/AAC renders, `ffprobe` JSON, `ebur128`, and `ass=` subtitle burn-in (`smoke_ffmpeg.mp4`, `cap5_captioned.mp4`) |
| **Local `faster-whisper` (`1.2.1`)** | **VERIFIED** (Windows) | Offline CPU `int8` transcription on WAV inputs (`RTF 0.537–0.628`, `.srt`/`.ass`/`.txt` outputs); pre-extract `.wav` from `.mp4` |
| **Edge TTS (`edge-tts 7.4.2`)** | **VERIFIED** (Windows) | Verified `48 kHz` WAV synthesis + `.srt` output (requires internet access) |
| **Playwright + System Chrome** | **VERIFIED** (Windows) | Headless local HTML screenshot captures visually inspected |
| **Remotion (`4.0.530`) + System Chrome** | **VERIFIED** (Windows) | Verified still & MP4 renders (`EditorialShowcase`, `QrCodeReel`); free for individuals and teams `<= 3` people |
| **Optional MCPs** (`kdenlive`, `context7`, etc.) | **UNTESTED** | Not invoked in this packaging workflow; skills degrade to FFmpeg/Remotion when absent |
| **macOS & Linux** | **UNTESTED** | No local test run; replace Windows `NUL` null sink with `/dev/null` |

---

## Install

### (a) `npx skills add` *(Tested by Us)*
```bash
npx skills add rudreshbl04-cloud/blrx-studio-antigravity-skills -a antigravity
```
*(Tested on Windows with `skills@1.10.1` and `-y` in an isolated workspace: installs all `11/11` skills into `<workspace>/.agents/skills/` and writes `skills-lock.json`. Because `skills add` installs `skills/` only, also copy `rules/00_always_on.md` into `<workspace>/.agents/rules/00_always_on.md`.)*

### (b) `agy plugin install` *(Untested)*
```bash
agy plugin install https://github.com/rudreshbl04-cloud/blrx-studio-antigravity-skills
```
*(Not tested: this repo ships standalone `skills/` + `rules/` rather than a `plugin.json` bundle, and `agy plugin install` targets global config rather than a workspace folder. See [docs/INSTALL.md](./docs/INSTALL.md).)*

### (c) Manual Copy into `<workspace>/.agents/skills/` *(Tested by Us)*
Copy all 11 folders from `skills/` into `<workspace>/.agents/skills/` (or your global Antigravity skills folder) and copy `rules/00_always_on.md` into `<workspace>/.agents/rules/00_always_on.md`. Verified in an isolated temporary Antigravity workspace test (`G5`).

---

## First Run & Configuration

1. Edit `rules/00_always_on.md` placeholders:
   - `<PROJECT_ROOT>`: folder on a high-free-space drive for projects, renders, and caches.
   - `<PROTECTED_PATHS>`: folders the agent must treat as read-only (global agent configs, MCP configs, finalized exports).
   - `<INSTALL_THRESHOLD_MB>`: ask-before threshold (default `200 MB`, hard cap `300 MB`).
2. **Remotion licence note:** Remotion is free for individuals and organizations of `3` people or fewer; larger for-profit organizations must check/obtain their own licence or use the FFmpeg/SVG fallback.
3. Start a session in Antigravity by typing:
   ```text
   Start BLRX session
   ```
   Then give your video idea or footage path (add `AUTO MODE` if you want hands-free execution after brief confirmation). See [docs/CONFIGURATION.md](./docs/CONFIGURATION.md).

---

## Example Run & QR Case Study

See [examples/qr-code-scratch-reel/](./examples/qr-code-scratch-reel/README.md) (text-only: `script.md`, `scene_spec.json`, `claims_register.csv`, `qr_demo_results.csv`).

- **Real benchmark:** Tested `26` real QR variants across Levels `L/M/Q/H` (`qrcode 8.2` + `zxing-cpp 3.2.1`): Level `L` (`25x25`) failed a `4.08%` diagonal scratch while Level `H` (`33x33`) passed (`3.06%` scratch & `14.39%` center logo), then failed at `20.21%` logo+scratch and `3.03%` erased corner finder pattern.
- **Technical QA vs Honest v01 Lesson:** Although `v01` (`41.066 s`, `-14.5 LUFS`, `0` decode/black/freeze hits) scored **`100 / 100`** on `FILE_12` technical/compliance metrics, human viewing showed it **"looked templated and AI-made"** because every scene reused one dark-card style with no real-world camera footage. That insight created `blrx-style-profiles` and `M1–M10` / `G1–G10`.

---

## Optional Companion Skills by Other Authors (Not Included)

The following external third-party skills are **not included** in this repository and can be reviewed/installed separately by the user:
- **`viral-short-form`** ([content-skills](https://github.com/vyralcontent/content-skills), MIT) — Stage 2 hook ideation (override any promotional mentions under BLRX free-only rules).
- **`claim-verify`** (`hummbl`, Apache-2.0) — Stage 1 & pre-post web claim verification (`web-only` + Privacy Gate).
- **`auto-captions-skill`** (MIT) — Automated captioning (review licence and strip any cloud API keys, tracking links, or posting/upload scripts before use).

---

## Limitations & Honest Notes

- **Human review is the final creative check:** Automated `ffprobe`, loudness, and contact-sheet gates catch defects, not taste.
- **TTS connectivity:** `edge-tts` requires internet access; offline environments must supply recorded audio or text-only cuts.
- **Third-party tools change:** Platform video specs, AI-disclosure rules, and upstream tool CLIs evolve—always re-verify official pages at Stage 9.
- **No virality promises:** BLRX skills never predict or guarantee reach, views, or engagement.
- **Default safe areas:** The `9:16` margins (`top 270 px`, `bottom 670 px`, `sides 65 px`, `extra 120 px right`) are conservative starting defaults marked `[VERIFY by phone preview]`.

---

## Safety, Privacy, Contributing, Roadmap & Credits

- **Safety & Privacy:** Never uploads automatically, keeps user originals read-only, enforces a fact-check Privacy Gate, and defaults to faceless ([docs/SAFETY_AND_PRIVACY.md](./docs/SAFETY_AND_PRIVACY.md), [SECURITY.md](./SECURITY.md)).
- **Contributing & Roadmap:** See [CONTRIBUTING.md](./CONTRIBUTING.md), [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md), and [docs/ROADMAP.md](./docs/ROADMAP.md).
- **Credits:** Methodological inspiration from *"The Complete AI Video Workflow"* by **Ankit Arora** (no text copied) and **`shorts-kit`** (`MIT` pipeline concepts restated in our own words; see [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md)).
- **Licence:** Released under the [MIT License](./LICENSE).
