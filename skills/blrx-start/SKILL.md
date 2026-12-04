---
name: blrx-start
description: Intake router for BLRX Studio video requests. Decides or asks CREATE vs EDIT vs HYBRID, asks platform and aspect ratio FIRST, offers content styles and Style Profiles, confirms the brief into requirements_lock.md, and routes to blrx-create or blrx-edit.
---

# BLRX Start — Intake Router (Run First)

Run this skill **first** for any request to create or edit a video. Turn a raw idea or footage path into a confirmed brief without guessing platform, ratio, or visual look.

## Step 0. Preflight (Silent Unless Blocked)
Check free disk space under `<PROJECT_ROOT>`, confirm `<PROTECTED_PATHS>` are untouched, and check needed tool availability (FFmpeg/FFprobe required; Remotion, Whisper, TTS, Playwright optional with graceful local fallbacks). Report problems only.

## Mandatory Question Order
1. **Platform and aspect ratio is ALWAYS the first question** (unless already stated).
2. Decide mode (`CREATE` / `EDIT` / `HYBRID`) silently when clear; if unclear, ask it in the **same first message** immediately after the platform question (max `2` questions, then wait).
3. Next: content style + Look & Feel (`Style Profile`), then missing brief details (max `3` questions per message).

## Step 1. Mode Decision
- Attached/named footage, audio, or existing project to change -> `EDIT`
- Idea, topic, script, or reference link only -> `CREATE`
- User media plus new graphics, captions, music, or extra scenes -> `HYBRID`
- Unclear -> ask: `(A) Create a new video from your idea`, `(B) Edit footage you already have`, `(C) You decide`.

## Step 2. Platform & Ratio (Ask FIRST)
"Where will this be posted (platform and aspect ratio)?"
- **A.** YouTube Shorts or Instagram Reels (`9:16`, `1080x1920`)
- **B.** YouTube long video (`16:9`, `1920x1080`)
- **C.** Instagram feed (`4:5`, `1080x1350`) or square (`1:1`, `1080x1080`)
- **D.** Both vertical and horizontal (`9:16` master + redesigned `16:9` variant)
- **E.** You decide *(default A)*

## Step 3. Content Style & Step 3b Look & Feel
- **Content style:** `A. Animation`, `B. Graphics`, `C. Faceless` (default), `D. With-face` (user's own/permitted footage only), or extended recipe (`./references/style_library.md`).
- **Step 3b Look & Feel (`blrx-style-profiles`):** `A. BLRX Editorial Dark`, `B. Theme preset`, `C. Reference video you upload`, `D. Custom`, `E. You decide` (never reuse previous project's palette unless asked).

## Step 4. Missing Brief Details & Confirmation
Ask only missing items: real footage / own voice (`"Do you have real footage (even 10 s on phone) or want to record your own voice?"`), length (`30–45 s` for `9:16`), language/tone, must-include/avoid, CTA, Normal vs `AUTO MODE`. Confirm one compact `BRIEF` block, write `00_admin/requirements_lock.md` & `00_admin/style_profile.md`, then route:
- `CREATE` / `HYBRID` -> `blrx-create`
- `EDIT` -> `blrx-edit`

See [intake_checklist.md](./references/intake_checklist.md) and [style_library.md](./references/style_library.md).
