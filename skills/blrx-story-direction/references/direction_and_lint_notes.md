# Story Direction, Fact Ledger & Lint Notes

## Fact Ledger & Pre-Render Discipline (BLRX Notes)
- **Facts before words -> visual language before words -> script final before TTS -> real TTS duration drives scene length.**
- Keep research in structured records (`01_research/claims_register.csv`), never loose prose: primary/institutional docs > encyclopaedic primary links > secondary articles.
- **Storyboard approval before scene code:** Complete `02_creative/storyboard.md`, `02_creative/scene_spec.json`, and Gate `G1` before Stage 5 motion graphics.
- **Pre-render lint checks:** Every factual line links to a verified `claim_id`; contested claims carry a `caveat`; caption/title text stays `>= 40 px` (`>= 56 px` body captions) and `<= 4` text elements/frame.
- **Recorded user voice (Edit / With-face):** Transcribe first, verify uncertain numbers/names with the user, cut via explicit EDL reasons, and verify spoken factual claims before final render.
- **"Evidence on disk" principle:** Exit code `0` means nothing until output files, `ffprobe` metadata, and inspected frames confirm success on disk.
