# Case Study — QR Code Scratch & Logo Test Reel (`qr-code-scratch-reel`)

> *Trademark notice:* **QR Code is a registered trademark of DENSO WAVE INCORPORATED.**  
> *Text-only case study:* No video, audio, music, or image binaries are included in this repository.

## Overview
- **Topic:** *Why a scratched or logo-covered QR code still scans — and when it breaks*
- **Format:** `9:16` vertical (`1080x1920 @ 30 fps`), `41.066 s` (`1232 frames`), `6` scenes (`S01–S06`)
- **Primary Sources (`claims_register.csv`):** Official `qrcode.com` documentation (`C01–C07`), local controlled experiment (`C08`, `qrcode 8.2` + `zxing-cpp 3.2.1` across 26 test images), and paid ISO standard (`C09`) marked `Unverified` and excluded.

## Real Local Experiment Summary (`qr_demo_results.csv`)
| Level | Official EC % | Grid | Clean | 28 px Diagonal Scratch | 38% Center Logo | Limit / Break Test |
|---|---|---|---|---|---|---|
| **L** | ~7% | `25x25` | PASS (`0.0%`) | **FAIL** (`4.08%`) | **FAIL** (`14.57%`) | `55%` block -> **FAIL** (`30.53%`) |
| **M** | ~15% | `29x29` | PASS (`0.0%`) | **FAIL** (`4.42%`) | **FAIL** (`14.82%`) | `55%` block -> **FAIL** (`30.44%`) |
| **Q** | ~25% | `29x29` | PASS (`0.0%`) | **PASS** (`3.68%`) | **FAIL** (`14.52%`) | `35%` block -> **PASS** (`12.34%`) |
| **H** | ~30% | `33x33` | PASS (`0.0%`) | **PASS** (`3.06%`) | **PASS** (`14.39%`) | Logo+scratch (`20.21%`) **FAIL**; erased finder (`3.03%`) **FAIL** |

## Technical QA & Honest v01 Lessons
- **Technical QA & Scorecard:** Master export (`41.066 s`, `-14.5 LUFS`, `-1.5 dBFS` true peak, `0` decode/black/freeze errors, `6/6` Whisper caption sync checks within `0–20 ms`) scored **`100 / 100`** on `FILE_12` rubric criteria.
- **Why v01 Still Triggered a Major System Upgrade:** Despite passing technical checks and `100/100` rubric metrics, human viewing of `v01` showed it **"looked fully AI-made, uniform, and templated"** — every scene used the same dark-card aesthetic (`Editorial Dark`), relied solely on generated/rendered visuals with no real-world camera elements, and held layouts too long between swaps.
- **What Changed After `v01`:** That feedback directly produced **`blrx-style-profiles`** (6 distinct visual presets + non-reuse rule + reference-video matching) and the **`M1–M10` / `G1–G10` anti-"AI-look" gates** (no consecutive identical layouts, `>= 2` real-world scenes or logged exception, `<= 3 s` visual holds, `~180 px` phone-size contact sheets, and `>= 3` listed viewer dislikes).
