# Installation Guide

BLRX Studio skills work with Google Antigravity's `.agents/skills/` discovery system.

## Option A — `npx skills add` *(Documented, Not Tested on This Repo)*
If you use the Skills CLI (`skills@1.10.1` documented in `free_tools_skills_mcps.md`):
```bash
npx skills add rudreshbl04-cloud/blrx-studio-antigravity-skills -a antigravity
```
> *Status:* **Documented, not tested by us** on this repository (verified `skills@1.10.1` CLI presence locally; not run against this repo).

## Option B — `agy plugin install` *(Documented, Not Tested on This Repo)*
If using Antigravity's plugin CLI (`agy plugin --help` verified `install <target>` exists; native plugins require `plugin.json`):
```bash
agy plugin install https://github.com/rudreshbl04-cloud/blrx-studio-antigravity-skills
```
> *Status:* **Documented, not tested by us** (this repository ships standalone skills under `skills/` + `rules/`, not a bundled `plugin.json`).

## Option C — Manual Copy into Workspace or Global Skills *(Tested by Us)*
1. Clone or download this repository.
2. Copy the 11 folders under `skills/` into your workspace `<workspace>/.agents/skills/` (or your global Antigravity skills folder).
3. Copy `rules/00_always_on.md` into `<workspace>/.agents/rules/00_always_on.md` and edit the `<PROJECT_ROOT>`, `<PROTECTED_PATHS>`, and `<INSTALL_THRESHOLD_MB>` placeholders.
4. Copy `templates/*` into `<PROJECT_ROOT>/_system/templates/` (optional reference copies).

> *Status:* **Tested by us** in an isolated temporary Antigravity workspace (`D:\BLRX-Projects\_publish\_test\`), validated for frontmatter, links, and `/blrx-start` dry-run order.

## Prerequisites (Windows Tested; macOS & Linux Untested)
- **Required for media/QA:** `ffmpeg` and `ffprobe` on `PATH` (tested with `9.0.2` on Windows).
- **Optional (verified on Windows):** `Python 3.11+` + `faster-whisper` (offline local captions), `edge-tts` (free online neural TTS; requires internet), `Playwright` + System Chrome, `Node.js` + `Remotion 4.x` (free for individuals and teams of `<= 3` people).
