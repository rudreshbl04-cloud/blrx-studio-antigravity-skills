# Posting Package & Local Backup Reference

## Output Naming Convention
```text
<PROJECT_ROOT>/<project>/07_render/final/
  <project>_<platform>_<ratio>_v01.mp4
  <project>_<platform>_<ratio>_v01_captions.srt
  <project>_cover_v01.png
```
Always bump the version number (`v01`, `v02`, ...) on re-exports; never overwrite an earlier export.

## Final Integrity Hash (PowerShell)
```powershell
Get-FileHash -Algorithm SHA256 "<PROJECT_ROOT>\<project>\07_render\final\<file>.mp4"
```

## Pre-Post Phone Preview Checklist
- [ ] Key text & captions stay clear of top/bottom/right platform UI overlays
- [ ] Video plays clearly on mute (headlines + captions convey full takeaway)
- [ ] Video plays cleanly with sound on (voice dominant, zero clipping, clean ending)
- [ ] AI disclosure toggle & attribution credits match `posting_package.md`
