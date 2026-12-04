# Changelog

All notable changes to BLRX Studio Antigravity Skills are documented in this file.

## [1.0.1] — 2026-12-04

### Changed
- Reworded review-gate terminology (`recall test`, `template tells`, `builder versus fresh reviewer`, `adjust values before redesigning`) across skills and references.
- Hardened `.github/workflows/validate.yml` (`permissions: contents: read`; commit-SHA pinned `actions/checkout` and `actions/setup-python`).
- Updated `README.md` and `docs/INSTALL.md` with verified `npx skills add` install results (`11/11` skills on Windows) and kept `agy plugin install` marked untested.

### Fixed
- Quoted `SKILL.md` frontmatter `description` fields containing `: ` (`blrx-audio`, `blrx-master-system`, `blrx-posting-package`, `blrx-style-profiles`) so strict YAML parsers used by `npx skills add` load all `11` skills cleanly.
- Added automated checks in `tools/validate.py` for unquoted description colons and disallowed review-gate phrases.

## [1.0.0] — 2026-12-04

### Added
- Packaged `11` standalone Antigravity skills under `skills/`: `blrx-start`, `blrx-create`, `blrx-edit`, `blrx-master-system`, `blrx-style-profiles`, `blrx-qa-scorecard`, `blrx-audio`, `blrx-visuals`, `blrx-free-resources`, `blrx-story-direction`, and `blrx-posting-package`.
- Added `rules/00_always_on.md` with `<PROJECT_ROOT>`, `<PROTECTED_PATHS>`, and `<INSTALL_THRESHOLD_MB>` configuration placeholders.
- Added `6` project templates under `templates/` (`requirements_lock.md`, `scene_spec.json`, `asset_manifest.csv`, `claims_register.csv`, `deviation_log.md`, `style_profile.md`).
- Added `9` documentation guides under `docs/` covering installation, architecture, how it was built, tools/MCP verification, configuration, lessons learned, safety/privacy, FAQ, and roadmap.
- Added sanitized text-only `examples/qr-code-scratch-reel/` case study (`script.md`, `scene_spec.json`, `claims_register.csv`, `qr_demo_results.csv`, and `README.md`).
- Added original geometric SVG/PNG brand assets (`tools/make_assets.py`), automated validator (`tools/validate.py`), and GitHub Actions CI (`.github/workflows/validate.yml`).
