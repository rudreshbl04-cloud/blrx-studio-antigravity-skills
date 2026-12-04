# Architecture

BLRX Studio separates **intake routing**, **creative/technical governance**, **per-project templates**, and **stage execution** so long agent runs do not drift or skip user requirements.

```mermaid
flowchart TD
  A[User Idea or Footage] --> B[Preflight: Disk Space, Protected Paths, Tools]
  B --> C{Mode?}
  C -->|Idea only| D[CREATE]
  C -->|Footage given| E[EDIT]
  C -->|Both| F[HYBRID]
  C -->|Unclear| Q1[Ask Create vs Edit with Platform Question]
  Q1 --> G
  D --> G[Ask Platform and Ratio FIRST]
  E --> G
  F --> G
  G --> H[Content Style + Step 3b Style Profile]
  H --> I[Brief Confirmation -> requirements_lock.md + style_profile.md]
  I -->|CREATE / HYBRID| J[blrx-create: Stages 0-9]
  I -->|EDIT| K[blrx-edit: Stages E0-E7]
  J --> L[Stage 7-8: Technical QA + 2-Round Review + 100-Pt Scorecard]
  K --> L
  L --> M[Stage 9 / E7: Posting Package + Local Archive]
  M --> N[User Posts Manually]
```

## Stage Tables

### Create / Hybrid Mode (`blrx-create`, 10 Stages: `0–9`)
| Stage | Name | Primary Skill / Gate | Key Outputs |
|---:|---|---|---|
| 0 | Initialize | `blrx-master-system`, `blrx-free-resources` | `requirements_lock.md`, `style_profile.md`, `project_manifest.json`, logs |
| 1 | Research & Facts | `blrx-story-direction` (fact ledger) | `01_research/claims_register.csv`, `sources.csv` |
| 2 | Direction, Script, Storyboard | `blrx-story-direction`, `blrx-style-profiles`, `G1`, `G6` | `02_creative/scene_spec.json`, `script.md`, `storyboard.md` |
| 3 | Assets & Licences | `blrx-free-resources`, `blrx-visuals` | `03_assets/asset_manifest.csv`, `03_assets/licences/*` |
| 4 | Voice, Music, SFX | `blrx-audio` | Narration WAV, Whisper timestamps, ducked `-14 LUFS` mix |
| 5 | Graphics & Animation | `blrx-visuals`, `G2`, `G4` | 3-frame style test + verified scene renders |
| 6 | Edit & Assemble | `blrx-create`, `G3`, `G5`, `G7` | Draft MP4, 1 fps draft contact sheet, timeline checklist |
| 7 | Final Render & Technical QA | `blrx-qa-scorecard` | Final MP4, `ffprobe`, black/freeze/loudness/decode/sync evidence |
| 8 | Creative Review & Scorecard | `blrx-qa-scorecard`, `G8–G10` | `08_qa/review-log.md` (min 2 rounds), 100-point scorecard |
| 9 | Posting Package & Backup | `blrx-posting-package` | `09_posting/posting_package.md`, cover, SRT, SHA256, `09_archive/` |

### Edit Mode (`blrx-edit`, 8 Stages: `E0–E7`)
`E0` Ingest & Protect -> `E1` Analyse -> `E2` Edit Plan -> `E3` Rough Cut -> `E4` Audio First -> `E5` Fine Cut, Graphics, Captions -> `E6` Final Render & QA -> `E7` Scorecard, Posting Package & Backup.
