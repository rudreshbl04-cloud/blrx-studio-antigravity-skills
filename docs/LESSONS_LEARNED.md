# Lessons Learned

Every major rule in BLRX Studio came from a concrete failure observed during real runs:

1. **Exit code `0` hides broken videos:** Early renders exited `0` with missing fonts, clipped captions, or `yuvj420p` color-range mismatches. *Fix:* Mandatory `ffprobe`, `blackdetect`, `freezedetect`, `ebur128`, and direct frame inspection (`read_file` on contact sheets and scene stills).
2. **Dark-card uniformity looks "AI-made":** Using one dark card template across every scene produced repetitive videos even when technical checks passed. *Fix:* Per-project `Style Profile` presets (`6` looks) + `M1–M10` & `G1–G10` anti-AI-look gates (no consecutive identical layouts, `<= 3 s` visual holds, `~180 px` phone contact sheets, multi-round `review-log.md`).
3. **Requirements silently drop in long sessions:** Multi-stage video runs drift if constraints live only in chat history. *Fix:* Numbered `R1..Rn` in `requirements_lock.md` verified at every stage gate, plus re-reading `scene_spec.json` at stage start.
4. **Silent font fallback breaks typography:** FFmpeg `drawtext` fails or falls back silently if system fontconfig lacks custom fonts. *Fix:* Explicit `fontfile` / `ass=` / `@font-face` paths verified by rendering a test frame before full production.
5. **Whisper `.mp4` wrapper rejection:** Local transcription CLI rejected `.mp4` containers directly (`Unsupported audio format`). *Fix:* Document pre-extracting `16 kHz` mono `.wav` via FFmpeg before running Whisper.
6. **Always verify real experiments before scripting:** Writing narration numbers before running a benchmark forces rewrites or inaccurate claims. *Fix:* Run local experiments (like the 26-test QR benchmark) before locking Stage 2 script numbers.
