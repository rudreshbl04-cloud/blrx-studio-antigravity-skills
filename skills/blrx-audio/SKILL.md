---
name: blrx-audio
description: "Free-only audio production workflow for BLRX Studio (Stage 4 & E4): voice selection, ffprobe duration reconciliation, local Whisper timestamps, licensed music, event-synced SFX map, FFmpeg sidechain ducking, and -14 LUFS loudness checks."
---

# BLRX Audio — Voice, Music, SFX & Mixing

Verify each audio tool with a tiny test before full production. Never assume a TTS tool can compose music, and never use copyrighted music without licence proof.

## Core Rules
- **Voice:** User's own voice (preferred), verified free TTS (`edge-tts` if internet available), or no voice (music + on-screen text). Never clone or imitate anyone's voice with AI.
- **Measure & Reconcile:** Measure real narration WAV duration with `ffprobe` and update `02_creative/scene_spec.json` to match real audio timing.
- **Word Timestamps:** Extract audio (`16 kHz` mono `.wav`) before passing to local Whisper (`faster-whisper`), or use verified TTS subtitle timings; proofread every line before caption rendering.
- **Music & SFX:** Use mood/BPM-matched free licensed tracks (save licence proof in `03_assets/licences/`, skip NC/ND); map SFX (`6–12 dB` below speech) directly to visual events in `scene_spec.json`.
- **Mix & Measure:** Duck music under speech with FFmpeg `sidechaincompress` + `loudnorm` (`-14 LUFS` target, true peak `<= -1 dBTP`), then measure via `ebur128`.

See [audio_recipes.md](./references/audio_recipes.md).
