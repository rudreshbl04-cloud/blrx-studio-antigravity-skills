# Roadmap

## Included in `v1.0.0`
- `11` standalone BLRX Studio skills (`blrx-start` through `blrx-posting-package`)
- `6` project templates (`requirements_lock`, `scene_spec.json`, `asset_manifest`, `claims_register`, `deviation_log`, `style_profile`)
- Generalized `rules/00_always_on.md` with `<PROJECT_ROOT>` & `<PROTECTED_PATHS>` placeholders
- `tools/validate.py` + GitHub Actions CI + original geometric SVG/PNG assets (`tools/make_assets.py`)
- Sanitized text-only `qr-code-scratch-reel` case study

## Added in `v1.0.1`
- Hardened review-gate terminology, commit-SHA pinned CI actions, and quoted skill frontmatter descriptions for strict YAML parsers
- Verified project-local `npx skills add rudreshbl04-cloud/blrx-studio-antigravity-skills -a antigravity -y` install (`11/11` skills on Windows)

## Planned / Open Improvements
- Cross-platform verification reports for **macOS** and **Linux** (tested paths, fontconfig behavior, `/dev/null` diagnostics)
- Optional `plugin.json` bundle support for `agy plugin install` if requested
- Automated pre-render lint helper script implementing `G4` text-size & `scene_spec.json` schema checks directly in `tools/`
- Additional verified non-dark Style Profile demo projects (`Paper Light`, `Warm Documentary`, `Minimal Mono`)
