# Configuration Guide

After copying `rules/00_always_on.md` into your workspace `.agents/rules/` folder, replace the three placeholders:

1. **`<PROJECT_ROOT>`:** Directory where video projects, renders, caches, and archives live (recommended: a drive with ample free space).
2. **`<PROTECTED_PATHS>`:** Paths the agent must never modify (for example: global Antigravity config, external MCP configs, unrelated codebases, and finalized v1–vN exports).
3. **`<INSTALL_THRESHOLD_MB>`:** Maximum download/install size allowed before requiring explicit confirmation (BLRX defaults to `200 MB` ask-before, `300 MB` hard cap).

## Remotion Licence Setting
Remotion is free for individuals and organizations/teams of `3` people or fewer. Larger for-profit organizations must either hold their own Remotion licence or disable Remotion in favor of FFmpeg + Python/SVG graphics (`blrx-visuals`). Record your eligibility once in `<PROJECT_ROOT>/_system/blrx_settings.json` so the agent does not re-ask every session.

## Gate Mode Selection
- **Normal Mode (Default):** Agent stops after every stage (`0–9` or `E0–E7`), posts a Stage Gate Report, and waits for `Approve Stage <n>` or `Revise Stage <n>: ...`.
- **AUTO MODE:** Include `AUTO MODE` in a video request to run all stages after brief confirmation without pausing between stages—while keeping every hard stop, free-only rule, QA check, and 100-point scorecard active, and never uploading.
