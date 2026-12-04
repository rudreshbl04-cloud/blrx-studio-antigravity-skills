# Changelog

All notable changes to BLRX Studio Antigravity Skills are documented in this file.

## [1.0.0] — 2026-12-04

### Added
- Packaged `11` standalone Antigravity skills under `skills/`: `blrx-start`, `blrx-create`, `blrx-edit`, `blrx-master-system`, `blrx-style-profiles`, `blrx-qa-scorecard`, `blrx-audio`, `blrx-visuals`, `blrx-free-resources`, `blrx-story-direction`, and `blrx-posting-package`.
- Added `rules/00_always_on.md` with `<PROJECT_ROOT>`, `<PROTECTED_PATHS>`, and `<INSTALL_THRESHOLD_MB>` configuration placeholders.
- Added `6` project templates under `templates/` (`requirements_lock.md`, `scene_spec.json`, `asset_manifest.csv`, `claims_register.csv`, `deviation_log.md`, `style_profile.md`).
- Added `9` documentation guides under `docs/` covering installation, architecture, how it was built, tools/MCP verification, configuration, lessons learned, safety/privacy, FAQ, and roadmap.
- Added sanitized text-only `examples/qr-code-scratch-reel/` case study (`script.md`, `scene_spec.json`, `claims_register.csv`, `qr_demo_results.csv`, and `README.md`).
- Added original geometric SVG/PNG brand assets (`tools/make_assets.py`), automated validator (`tools/validate.py`), and GitHub Actions CI (`.github/workflows/validate.yml`).
