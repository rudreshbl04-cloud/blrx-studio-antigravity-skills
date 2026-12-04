# Tools and MCPs (Verified vs Untested)

BLRX Studio never assumes a tool works because it is installed or listed. Every tool starts as `INSTALLED BUT NOT TESTED` until a small smoke test passes in the active environment.

## Windows Test Results Observed in Session Smoke Tests
| Tool | Status | Observed Test Evidence | Notes |
|---|---|---|---|
| **FFmpeg & FFprobe** (`9.0.2`) | **VERIFIED** | 1s & 5s `1080x1920` H.264/AAC renders, `ffprobe` JSON metadata, `ebur128`, `ass=` caption burn-in | Required core binary; `drawtext` needs explicit `fontfile` on Windows |
| **Local Whisper** (`faster-whisper 1.2.1` + `av 18.1.1`) | **VERIFIED** | Offline CPU `int8` transcription on 2.47 s & 5.00 s WAVs (`RTF 0.537–0.628`, accurate `.srt`/`.ass`) | Pre-extract `.wav` from `.mp4` before transcription; uses cached `base` model |
| **Edge TTS** (`edge-tts 7.4.2`) | **VERIFIED** | Synthesized `2.47 s` & `3.86 s` `48 kHz` WAV + SRT | Free neural voices; requires internet access |
| **Playwright + System Chrome** | **VERIFIED** | Headless local HTML capture (`1080x1920` / `640x360` PNGs inspected) | Uses already-installed System Chrome without extra browser downloads |
| **Remotion** (`4.0.530` + System Chrome) | **VERIFIED** | Still & MP4 renders (`EditorialShowcase`, `QrCodeReel`, visually inspected) | Free for individuals & teams `<= 3` people; FFmpeg/SVG fallback if unused |
| **Optional MCPs** (`kdenlive`, `context7`, craft MCPs) | **UNTESTED** (in this pack) | Declared in host configs only; not invoked during skill packaging | Skills degrade cleanly to FFmpeg/Remotion/search when absent |
| **macOS & Linux** | **UNTESTED** | Not executed in this project | Replace Windows `NUL` sink with `/dev/null` |
