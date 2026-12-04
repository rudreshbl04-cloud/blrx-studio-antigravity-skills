# Master Rules & Honesty Standards

## Allowed Tool Capability Statuses
`VERIFIED` | `INSTALLED BUT NOT TESTED` | `PARTIALLY WORKING` | `BLOCKED` | `UNAVAILABLE` | `PERMISSION REQUIRED` | `NOT APPLICABLE`

## Allowed QA Statuses
`PASS` | `FAIL` | `BLOCKED` | `NOT APPLICABLE`

## The 14 Anti-Failure Rules (Summary)
1. **Requirements Lock:** Number every user requirement (`R1..Rn`) in `00_admin/requirements_lock.md` and report `MET / PARTIAL / NOT MET / DEFERRED` at every gate.
2. **Scene Spec Single Source of Truth:** All edits, renders, and audio reconciliation read/update `02_creative/scene_spec.json`.
3. **Evidence Before Claim:** File path + `ffprobe`/frame inspection/loudness measurement required before claiming "done" or "PASS".
4. **Look at the Work:** View extracted frames and contact sheets; never infer visual quality from code alone.
5. **Tool Preflight:** Verify input schema, paths, dependencies, and disk space before running.
6. **One Change, Then Verify:** Change one parameter or scene at a time and re-inspect.
7. **Two-Attempt Limit:** Stop after two failures of the same operation and diagnose (`failure_playbook.md`).
8. **Deviation Log:** Record every substitution, skipped step, or rule conflict in `00_admin/deviation_log.md`.
9. **Re-Read at Stage Start:** Re-read rules, Requirements Lock, Style Profile, and `scene_spec.json` at every stage start.
10. **Handoff Contract:** Next stage consumes only outputs that passed prior exit checks.
11. **Right Tool, Right Job:** Deterministic edits -> FFmpeg; programmatic motion -> Remotion; structured browser capture -> Playwright; editable timelines -> Kdenlive XML/MCP.
12. **Approval Gates Are Real:** Normal mode waits at every stage; `AUTO MODE` still enforces every check and never uploads.
13. **Free-Only Gate:** Confirm zero cost and save licence proof before using any tool, font, asset, or track.
14. **Startup Protocol:** Check disk space and tool readiness before production.
