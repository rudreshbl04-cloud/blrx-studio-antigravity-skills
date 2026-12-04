# Contributing to BLRX Studio Antigravity Skills

Thank you for helping improve BLRX Studio's skill workflow.

## Guidelines

1. **Stay free-only:** Never add steps or recommendations that require paid APIs, credit packs, paid SaaS tiers, or trial-gated tools.
2. **Preserve safety & privacy:** Never include personal local paths, usernames, tokens, credentials, media binaries, fonts, or copyrighted third-party files.
3. **Keep skills lean:** Each `SKILL.md` must keep valid YAML frontmatter (`name` matching folder, `description` <= 300 characters) and stay under `12,000` characters, moving long detail into `references/`.
4. **Evidence over assumption:** Document clearly what is **verified** on a real machine versus what is **documented/untested**.
5. **Run validation before opening a PR:**
   ```bash
   python tools/validate.py
   ```
6. Use conventional commit prefixes (`feat:`, `fix:`, `docs:`, `chore:`) and fill out `.github/PULL_REQUEST_TEMPLATE.md`.
