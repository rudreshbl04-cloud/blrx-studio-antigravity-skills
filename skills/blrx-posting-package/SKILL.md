---
name: blrx-posting-package
description: "Stage 9 and E7 delivery preparation (never uploads): re-verifies platform specs and AI-disclosure rules from official help pages, compiles captions/hashtags/SRT/alt-text/credits, computes SHA256 hashes, and archives locally under 09_archive."
---

# BLRX Posting Package & Local Backup (Never Uploads)

Prepares everything the user needs to post manually. **The agent never uploads, schedules, logs into accounts, or posts to any platform.**

## Stage 9 / E7 Checklist
1. **Re-verify platform specs & AI disclosure rules:** Fetch current official help pages for each target platform (`YouTube Shorts`, `Instagram Reels`, etc.) and record the URL + access date in `09_posting/posting_package.md`.
2. **Platform variants:** Keep the approved master untouched; export platform-specific files separately if specs differ (`<project>_<platform>_<ratio>_v01.mp4`).
3. **Copy & Accessibility:** Write accurate title/caption, `3–5` specific hashtags, pinned comment/source links (every factual statement traced to `claims_register.csv`), cover frame verified at small grid size, `.srt` captions, and short alt text.
4. **AI-Disclosure Decision:** List every AI-generated or synthetic element (TTS voice, visuals, music) and record the platform-rule decision with reasoning.
5. **Credits & Compliance:** Compile verbatim attribution (`CC BY` assets, music credits, source labels) and confirm zero `NC`/`ND` or unverified assets remain.
6. **Integrity & Local Archive:** Record `SHA256` hashes and copy master MP4, SRT, cover, `scene_spec.json`, logs, QA reports, scorecard, and licence proofs to `<PROJECT_ROOT>/<project>/09_archive/<YYYY-MM-DD>/`.

See [delivery_and_backup_template.md](./references/delivery_and_backup_template.md).
