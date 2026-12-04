# How It Was Built

BLRX Studio grew iteratively across real local video production runs on Windows rather than from theoretical prompt templates:

1. **Master System 2.0 & 2.1 (Modular Playbook):**
   - Early runs showed that mixing environment audits with daily production caused agents to forget user constraints, trust encoder exit code `0` without viewing frames, or invent missing visuals.
   - The system was split into `13` modular rule/playbook files (`FILE_01`–`FILE_13`) introducing `requirements_lock.md`, `scene_spec.json` as single source of truth, `claims_register.csv`, `deviation_log.md`, the `2`-attempt failure stop rule, and an evidence-backed `100`-point scorecard.
2. **Pack 3.0 (Router + Workflows + Reference):**
   - Added a strict intake router (`blrx-start`) so agents ask **platform and aspect ratio first**, confirm mode (`CREATE` / `EDIT` / `HYBRID`), offer content styles, and support both Normal (stage-gated) and `AUTO MODE` runs.
   - Updated the `9:16` safe-area default to a conservative mobile boundary (`top 270 px`, `bottom 670 px`, `sides 65 px`, `extra 120 px` right `[VERIFY by phone preview]`).
3. **Patch 3.1 (Style Profiles, Story Direction & Anti-"AI-Look" Gates):**
   - Feedback on early dark-card renders showed that reusing one dark-card look produced uniform, template-looking videos.
   - Added per-project **Style Profiles** (`6` presets + custom + reference-video matching), **Story & Direction Toolkit** (story skeleton, one-shot-one-action formula, assets-first, draft-first), and **`M1–M10` / `G1–G10` anti-"AI-look" gates** (no consecutive identical layouts, `>= 40 px` text floor, `<= 3 s` visual holds, `~180 px` phone contact sheets, multi-round `review-log.md`).
4. **Public Skills Packaging:**
   - Consolidated the workspace rules, `13` playbooks, and `10` reference guides into `11` standalone skills (`skills/*`), `6` templates (`templates/*`), generalized `<PROJECT_ROOT>` rules (`rules/00_always_on.md`), and automated hygiene checks (`tools/validate.py`).
