# Candidate Free Sources & Tool Routing

## Candidate Media Sources (Verify Licence Page Every Time)
| Need | Candidate Sources |
|---|---|
| Stock video & images | Pexels, Pixabay, Mixkit, Wikimedia Commons, Openverse, NASA media |
| Official product visuals | Vendor press kit or official docs (credit source) |
| Music | YouTube Audio Library, Free Music Archive (per-track), Incompetech (`CC BY` credit), Mixkit |
| SFX | Freesound (`CC0` / `CC BY` only), Mixkit, Kenney (`CC0`), YouTube Audio Library |
| Fonts | SIL Open Font License (`OFL`) / open fonts (ask user before installing) |

## Tool Routing Defaults (With Graceful Fallbacks)
- **Inspect media:** `ffprobe` (required)
- **Trim, scale, mux, captions, loudness, QA:** `ffmpeg` (required)
- **Programmatic motion:** `Remotion` -> fallback `FFmpeg` + `PIL`/SVG
- **Browser capture:** `Playwright + System Chrome` -> fallback manual/OBS screen capture
- **Transcription:** local `faster-whisper` -> fallback manual transcript / user notes
- **Narration:** user's own voice or verified free TTS -> fallback text + music only
