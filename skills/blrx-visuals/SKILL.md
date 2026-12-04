---
name: blrx-visuals
description: Visual sourcing, graphics, animation, backgrounds, safe-area layout defaults, and Canva free-plan limits for BLRX Studio (Stage 3 & 5). Covers Remotion, FFmpeg, Playwright UI captures, and frame inspection.
---

# BLRX Visuals — Graphics, Animation & Safe Areas

Always inspect rendered stills (`read_file`) before proceeding—never trust tool exit codes alone.

## Asset & Visual Toolbox (Fallback Gracefully if Optional Tools Are Absent)
- **Kinetic typography & motion graphics:** Remotion (if installed & eligible) -> FFmpeg + Python/SVG fallback.
- **Screen recordings & live UI proof:** Playwright + System Chrome -> user's own screen recordings (blur private data).
- **Static covers, infographics, title cards:** Canva free plan (static PNG/JPG export only; no paid video/resize/Pro elements) -> local Pillow/SVG scripts.
- **Remotion licence note:** Free for individuals and organizations of up to `3` people; larger for-profit organizations require their own Remotion licence (skip Remotion and use FFmpeg/SVG if not eligible).

## Mandatory 9:16 Safe Area & Readability Defaults (`1080x1920`)
- **Safe area `[VERIFY by phone preview]`:** Top `>= 270 px` (~14%), Bottom `>= 670 px` (~35%), Sides `>= 65 px`, Extra `120 px` on the right (`MarginR=185` in ASS) to clear Reels/Shorts action buttons.
- **Text sizes:** Body captions `>= 56 px` (max 2 lines, `6–8` words/chunk); `>= 40 px` minimum floor for all other on-screen text/labels (`16:9` and `4:5` redesign layouts instead of cropping).
- **Backgrounds & Transitions:** One consistent background family from `00_admin/style_profile.md` per video; one primary transition style plus at most one accent.

See [visual_standards_and_canva.md](./references/visual_standards_and_canva.md).
