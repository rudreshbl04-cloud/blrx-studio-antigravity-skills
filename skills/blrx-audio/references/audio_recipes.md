# Audio Mixing & Loudness Recipes

## Sidechain Ducking + Loudness Normalization (Test on 5 s First)
```powershell
ffmpeg -i narration.wav -i music.mp3 -filter_complex "[0:a]asplit=2[vo][sc];[1:a]volume=0.5[m];[m][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[duck];[vo][duck]amix=inputs=2:duration=first:dropout_transition=0[mix];[mix]loudnorm=I=-14:TP=-1:LRA=11[a]" -map "[a]" mix.wav
ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null NUL
```

## Targets & Sync Checks
- **Integrated loudness:** near `-14 LUFS` (acceptable `-16` to `-12`)
- **True peak:** `<= -1.0 dBTP` (`0` clipping samples)
- **Fades:** Music fade-in `0.5–1 s`, fade-out `1–2 s`
- **Sync checks:** Verify at least `3` narration/visual/caption sync points (`start`, `middle`, `end`) within `150–200 ms`
- **Local Whisper note:** If starting from `.mp4`, pre-extract `.wav` (`ffmpeg -y -i clip.mp4 -vn -ac 1 -ar 16000 audio.wav`) before running local Whisper transcription.
