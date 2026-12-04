# Frequently Asked Questions

**1. Can BLRX Studio automatically post to YouTube, Instagram, or TikTok?**  
No. Never uploading or scheduling is a permanent hard stop. Stage 9 (`blrx-posting-package`) prepares the caption, hashtags, cover frame, `.srt`, alt text, AI-disclosure notes, and credits for manual posting.

**2. Do I need paid AI APIs or subscriptions?**  
No. The entire workflow is strictly free-only (`FFmpeg`, `FFprobe`, local `faster-whisper`, `Playwright` + System Chrome, optional `Remotion` for eligible small teams/individuals, and free-licensed assets).

**3. What if I don't have Remotion, Whisper, or Playwright installed?**  
Every skill degrades gracefully: if an optional tool is missing, the agent reports `UNAVAILABLE` / `BLOCKED` and falls back to `FFmpeg` + Python/SVG stills or manual scripts/transcripts without fabricating outputs.

**4. Why does `blrx-start` always ask platform and aspect ratio first?**  
Because `9:16` Shorts/Reels, `16:9` YouTube long-form, and `4:5` feed posts have completely different safe zones, pacing, and layout rules. Designing for `9:16` and cropping later breaks readability.

**5. Why did the QR case study score `100/100` in its report yet still trigger new anti-"AI-look" rules?**  
The `100/100` score measured technical conformance, source verification, and Brand Lock compliance (`FILE_12`), whereas human viewing showed that reusing the same dark card template felt too uniform. That feedback directly led to `blrx-style-profiles` and `M1–M10` / `G1–G10`.
