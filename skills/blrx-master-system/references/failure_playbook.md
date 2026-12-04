# Failure Playbook (2-Attempt Stop Rule)

When any command, render, or tool fails **twice**, stop retrying blindly:
1. Capture the exact command, exit code, and full error message.
2. Classify root cause: missing binary/package, wrong CLI flag/schema, fontconfig/missing font, pixel-format mismatch (`yuvj420p` vs `yuv420p`), disk space/temp path issue, or missing external network.
3. Check the proven fallback path:
   - Missing Remotion / Chrome -> fall back to FFmpeg `filter_complex` + Python PIL/SVG stills.
   - FFmpeg `drawtext` fontconfig error -> pass explicit `fontfile=...` or use FFmpeg `ass=` (`libass`) or Remotion `@font-face`.
   - Offline TTS blocked (`edge-tts` needs internet) -> pause and ask user for own voice recording or approved offline fallback.
   - Local transcription `.mp4` unsupported -> pre-extract `16 kHz` mono `.wav` via FFmpeg before running Whisper.
4. Apply **one change**, re-run, verify output on disk, and record the fix in `00_admin/production_log.md`.
