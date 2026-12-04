---
name: blrx-master-system
description: "Core BLRX Studio production governance: authority order, 14 anti-failure rules, Requirements Lock, scene_spec.json single source of truth, failure playbook (2-attempt rule), and graceful tool fallbacks."
---

# BLRX Master System

Governance layer for all BLRX Studio skills. Every request starts with `blrx-start`, locks requirements into `00_admin/requirements_lock.md`, drives production from `02_creative/scene_spec.json`, and requires session evidence before claiming completion.

## Authority Order
1. **User's current explicit message** (logged in `00_admin/deviation_log.md` if overriding defaults)
2. **BLRX Master Rules** (`rules/00_always_on.md`): free-only gate, `<PROJECT_ROOT>` storage, install/download gates, protected paths, honesty statuses, 14 anti-failure rules
3. **Visual Authority / Style Profile:** `00_admin/style_profile.md` > BLRX `Editorial Dark` default (`>= 40 px` text floor, `>= 56 px` body captions, `9:16` safe area)
4. **Workflow Sequence:** `blrx-start` -> `blrx-create` (`0–9`) or `blrx-edit` (`E0–E7`)
5. **Companion / Third-Party Skills** (advisory; overridden by 1–4)
6. **Tool defaults**

## Core Method & Failure Rules
- **14 Anti-Failure Rules:** Requirements Lock, `scene_spec.json` source of truth, evidence before claim (exit code `0` is not proof), inspect frames/audio, tool preflight, one change then verify, **2-attempt failure stop rule**, Deviation Log, re-read at stage start, handoff contract, right tool for the job, real approval gates, free-only gate, startup thinking protocol.
- **Graceful Degradation:** If Remotion, Whisper, Playwright, or an optional MCP is unavailable, report the gap honestly (`BLOCKED` / `UNAVAILABLE`) and fall back to verified local FFmpeg/Python/Remotion paths without fabricating results.

See [master_rules.md](./references/master_rules.md) and [failure_playbook.md](./references/failure_playbook.md).
