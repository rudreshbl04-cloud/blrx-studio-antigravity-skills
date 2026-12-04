# Style Presets & Reference-Video Workflow

## Theme Preset Table (Starting Points — Verify Installed Fonts & Contrast)
| Preset | Palette (bg / text / accent / accent 2) | Free OFL / Open Type | Motion & Texture | Sound | Best For |
|---|---|---|---|---|---|
| **Editorial Dark** | `#0B0B0E` / `#F4F2ED` / `#2B3DFF` / `#A4A4AE` | `Anton`, `Sentient Italic` or `Instrument Serif Italic`, `Inter` | Controlled cuts, subtle glow | Minimal electronic, precise SFX | Tech explainers |
| **Paper Light** | `#F6F1E7` / `#1B1B1B` / `#E4572E` / `#2E6F6B` | `Playfair Display`, `Inter` | Gentle slides, paper grain, soft shadows | Light acoustic, soft clicks | Concepts, how things work |
| **Neon Night** | `#070B1A` / `#E8F1FF` / `#00E5FF` / `#FF3DCB` | `Space Grotesk`, `JetBrains Mono` | Fast snaps, glow, rare glitch | Synth, punchy hits | Cyber, AI, gadgets |
| **Warm Documentary** | `#1C1713` / `#F3E9DC` / `#D98E04` / `#3E8E8B` | `DM Serif Display`, `DM Sans` | Slow push-ins, film grain, parallax | Warm ambient, room tone | Stories, history |
| **Pop Sticker** | `#FFD60A` / `#111111` / `#FF3B30` / `#3A86FF` | `Bebas Neue` or `Archivo Black`, `Inter` | Bouncy, hard shadows, quick cuts | Upbeat, playful SFX | Fun facts, myths |
| **Minimal Mono** | `#FFFFFF` / `#0A0A0A` / one accent / `#9A9A9A` | `Inter` (heavy), `IBM Plex Mono` | Big type, whitespace, crisp cuts | Quiet, sparse | Statements, numbers |

## Reference-Video Matching (Option C)
Use **only** a local video file supplied by the user (never download platform videos). Learn general visual technique only; never copy scripts, sequences, logos, or likenesses.
1. `ffprobe`: duration, resolution, fps, audio streams.
2. Contact sheet (`1 fps`) and scene-cut cadence (average shot length, longest hold).
3. Dominant colours per scene (PIL/OpenCV if available) -> map to palette roles.
4. View frames for typography feel, caption style, layout variety, shot scale, motion, and texture.
5. Audio profile: loudness, music presence, SFX density, voice vs text-only.
6. Write `00_admin/style_profile.md` plus a `"Borrow vs Do NOT Copy"` table (separating measurements from estimates).
7. Choose the closest installed free font (never claim exact font match by eye).
8. Render a 3-frame style test with **new** content and compare side-by-side before full production.
