---
name: blrx-free-resources
description: Free-only resource policy, per-asset licence verification protocol, allowed free media/music/SFX/font sources, and install/download approval gate (200 MB ask-before, 300 MB hard cap) for BLRX Studio.
---

# BLRX Free Resources & Install Gate

Zero additional cost across the entire pipeline: no paid subscriptions, paid APIs, credit packs, or "free trials". Unknown cost or unclear licence means **not allowed yet**.

## Per-Asset Licence Protocol (`03_assets/licences/`)
1. Open the asset's own page and current site licence page at download time.
2. Record in `03_assets/asset_manifest.csv`: `asset_id, url, licence, licence_url, date_checked, creator, attribution_required, exact_credit_text, commercial_use_allowed`.
3. Save screenshot or verbatim text proof into `03_assets/licences/`.
4. **Allowed:** Public Domain, `CC0`, `CC BY` (with Stage 9 attribution), or permissive royalty-free commercial licences.
5. **Forbidden:** `NC` (NonCommercial), `ND` (NoDerivatives), "editorial use only", unclear terms, watermarks, or implied third-party endorsements.

## Tool / Skill / Dependency Install Gate
Before installing or downloading any new tool, skill, MCP, or model:
1. Confirm an existing verified tool cannot already do the job.
2. Review licence, source URL, size, and destination under `<PROJECT_ROOT>`.
3. Ask explicit user approval before any install, font addition, or download over `<INSTALL_THRESHOLD_MB>` (default `200 MB`; hard cap `300 MB`).
4. Run one tiny smoke test after install and record `VERIFIED` / `PARTIALLY WORKING` / `BLOCKED`.

See [free_sources_and_tools.md](./references/free_sources_and_tools.md).
