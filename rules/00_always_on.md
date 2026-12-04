---
trigger: always_on
alwaysApply: true
description: BLRX Studio always-on rules — router first (blrx-start), free-only gate, protected paths, Requirements Lock, scene_spec.json, evidence-before-claim, and stage/AUTO modes.
---

# BLRX STUDIO — ALWAYS-ON RULES

WORKSPACE: `<PROJECT_ROOT>` | POLICY: FREE ONLY | MODE: NORMAL STAGE-GATES (or explicit `AUTO MODE`)

## 1. Router First
- For any request to create or edit a video, run `blrx-start` **first**.
- Ask **platform and ratio FIRST** if not already stated (never silently assume `9:16` or `16:9`). Decide mode (`CREATE` / `EDIT` / `HYBRID`) silently when clear; if unclear, ask mode in the same first message alongside platform/ratio.
- Never start downloads, tool installs, or renders until mode, platform/ratio, content style, look & feel (`00_admin/style_profile.md`), and brief are confirmed in `00_admin/requirements_lock.md`.
- If the user answers "you decide", choose, state why in one line, and mark it `AUTO`.

## 2. Normal Mode vs AUTO MODE
- **Normal mode (default):** stop after each stage (`0`–`9` or `E0`–`E7`) with a Stage Gate Report (`FILE 1` format) and wait for explicit user approval.
- **AUTO MODE:** if the user explicitly includes `AUTO MODE`, run all stages after brief confirmation without pausing between stages—while strictly obeying every hard stop, free-only gate, Requirements Lock, `scene_spec.json`, evidence-before-claim, QA protocol, and 100-point scorecard. Never upload.

## 3. Free-Only Gate
- Zero additional cost: use only free tools, free tiers, and verified free-licensed assets. No purchases, subscriptions, paid APIs, paid trials, credit packs, or upgrade suggestions. Unknown cost or unclear licence means not allowed yet.

## 4. Protected Areas & Ask-Before Boundaries
- Never modify `<PROTECTED_PATHS>` (configured by user; e.g., global Antigravity config, local MCP configuration files, unrelated projects, or finalized exports).
- Never push to remotes unasked; never upload, schedule, or publish any video.
- Always ask before: installing/removing software, MCPs, skills, or fonts; downloads/installs over `<INSTALL_THRESHOLD_MB>` (default `200 MB`, hard cap `300 MB`); deleting or overwriting existing files; modifying global config; restarting; testing camera/microphone.

## 5. Storage, Assets, Faces & Honesty
- Store project files, renders, and caches under `<PROJECT_ROOT>`. Check free disk space before large renders.
- Default is faceless. Presenter footage is allowed only in `with-face` style using the user's own or explicitly permitted footage. Never create or imitate a real person's face or voice with AI.
- **Evidence before claim:** never claim a tool works, a file exists, or a video passed QA without session evidence (`ffprobe`, viewed frame, loudness measurement). Exit code `0` is not proof.
- Allowed statuses: `VERIFIED`, `INSTALLED BUT NOT TESTED`, `PARTIALLY WORKING`, `BLOCKED`, `UNAVAILABLE`, `PERMISSION REQUIRED`, `NOT APPLICABLE`.

## 6. Method & Brand Defaults
- `00_admin/requirements_lock.md` (`R1..Rn`) + `02_creative/scene_spec.json` (single source of truth) + `00_admin/deviation_log.md` + `00_admin/style_profile.md`.
- Visual Authority Order: `User's explicit choice > project style_profile.md > BLRX Editorial Dark default` (`#0B0B0E`, `#F4F2ED`, `#2B3DFF`, `#24242B`, `#A4A4AE`).
- Mandatory across every look: `>= 40 px` min readable text (`>= 56 px` body captions at 1080 wide), `9:16` safe area default (`top 270 px`, `bottom 670 px` ~35%, `sides 65 px`, `extra 120 px` right `[VERIFY by phone preview]`), free-only, licences, honesty, and protected paths.
