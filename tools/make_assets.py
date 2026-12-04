#!/usr/bin/env python3
"""Generate original BLRX Studio SVG logos, feature icons, README banners, and social preview."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ICONS = ASSETS / "icons"

PALETTE = {
    "near_black": "#0B0B0E",
    "off_white": "#F4F2ED",
    "electric_blue": "#2B3DFF",
    "blue_bright": "#5A6BFF",
    "graphite": "#24242B",
    "muted": "#A4A4AE",
}


def write_svgs() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    ICONS.mkdir(parents=True, exist_ok=True)

    # Pure geometric logo marks (no embedded text/fonts, shapes only)
    logo_dark = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-label="BLRX Studio Mark Dark">
  <rect width="128" height="128" rx="24" fill="#0B0B0E"/>
  <rect x="10" y="10" width="108" height="108" rx="18" fill="none" stroke="#24242B" stroke-width="3"/>
  <rect x="26" y="26" width="22" height="76" rx="4" fill="#F4F2ED"/>
  <polygon points="56,36 102,64 56,92" fill="#2B3DFF"/>
  <rect x="86" y="26" width="16" height="16" rx="4" fill="#5A6BFF"/>
</svg>
"""
    logo_light = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-label="BLRX Studio Mark Light">
  <rect width="128" height="128" rx="24" fill="#F4F2ED"/>
  <rect x="10" y="10" width="108" height="108" rx="18" fill="none" stroke="#D5D2CA" stroke-width="3"/>
  <rect x="26" y="26" width="22" height="76" rx="4" fill="#0B0B0E"/>
  <polygon points="56,36 102,64 56,92" fill="#2B3DFF"/>
  <rect x="86" y="26" width="16" height="16" rx="4" fill="#24242B"/>
</svg>
"""
    (ASSETS / "logo-dark.svg").write_text(logo_dark, encoding="utf-8")
    (ASSETS / "logo-light.svg").write_text(logo_light, encoding="utf-8")

    # 16 small geometric SVG feature icons (24x24 viewBox, shapes only)
    icon_shapes = {
        "router": '<circle cx="6" cy="12" r="3" fill="#2B3DFF"/><path d="M9 12h5l4-5M14 12l4 5" stroke="#5A6BFF" stroke-width="2" fill="none" stroke-linecap="round"/>',
        "stages": '<rect x="3" y="5" width="4" height="14" rx="1" fill="#5A6BFF"/><rect x="10" y="5" width="4" height="14" rx="1" fill="#2B3DFF"/><rect x="17" y="5" width="4" height="14" rx="1" fill="#A4A4AE"/>',
        "lock": '<rect x="5" y="11" width="14" height="9" rx="2" fill="#2B3DFF"/><path d="M8 11V8a4 4 0 0 1 8 0v3" stroke="#A4A4AE" stroke-width="2" fill="none"/>',
        "spec": '<rect x="4" y="3" width="16" height="18" rx="2" fill="none" stroke="#5A6BFF" stroke-width="2"/><line x1="8" y1="8" x2="16" y2="8" stroke="#2B3DFF" stroke-width="2"/><line x1="8" y1="12" x2="16" y2="12" stroke="#A4A4AE" stroke-width="2"/><line x1="8" y1="16" x2="13" y2="16" stroke="#A4A4AE" stroke-width="2"/>',
        "evidence": '<circle cx="11" cy="11" r="6" fill="none" stroke="#5A6BFF" stroke-width="2"/><line x1="15.5" y1="15.5" x2="20" y2="20" stroke="#2B3DFF" stroke-width="2.5" stroke-linecap="round"/><polyline points="8.5,11 10.5,13 14,9" fill="none" stroke="#5A6BFF" stroke-width="2"/>',
        "claims": '<polygon points="12,3 20,7 20,13 12,21 4,13 4,7" fill="none" stroke="#2B3DFF" stroke-width="2"/><polyline points="8.5,12 11,14.5 15.5,9.5" fill="none" stroke="#5A6BFF" stroke-width="2"/>',
        "demo": '<rect x="3" y="4" width="18" height="14" rx="2" fill="none" stroke="#5A6BFF" stroke-width="2"/><polygon points="10,8 16,11 10,14" fill="#2B3DFF"/><line x1="8" y1="20" x2="16" y2="20" stroke="#A4A4AE" stroke-width="2"/>',
        "style": '<circle cx="9" cy="10" r="5" fill="#2B3DFF" opacity="0.85"/><circle cx="15" cy="14" r="5" fill="#5A6BFF" opacity="0.85"/>',
        "anti-ai": '<rect x="3" y="4" width="8" height="7" rx="1" fill="#2B3DFF"/><rect x="13" y="4" width="8" height="7" rx="1" fill="#5A6BFF"/><rect x="3" y="13" width="18" height="7" rx="1" fill="#24242B" stroke="#A4A4AE" stroke-width="1.5"/>',
        "qa": '<rect x="3" y="4" width="18" height="16" rx="2" fill="none" stroke="#2B3DFF" stroke-width="2"/><polyline points="6,13 10,13 12,8 14,16 16,12 18,12" fill="none" stroke="#5A6BFF" stroke-width="2"/>',
        "scorecard": '<rect x="4" y="13" width="4" height="7" fill="#A4A4AE"/><rect x="10" y="9" width="4" height="11" fill="#5A6BFF"/><rect x="16" y="4" width="4" height="16" fill="#2B3DFF"/>',
        "audio": '<rect x="4" y="9" width="2.5" height="6" rx="1" fill="#5A6BFF"/><rect x="8.5" y="5" width="2.5" height="14" rx="1" fill="#2B3DFF"/><rect x="13" y="7" width="2.5" height="10" rx="1" fill="#5A6BFF"/><rect x="17.5" y="10" width="2.5" height="4" rx="1" fill="#A4A4AE"/>',
        "captions": '<rect x="3" y="5" width="18" height="14" rx="2" fill="none" stroke="#5A6BFF" stroke-width="2"/><line x1="6" y1="13" x2="11" y2="13" stroke="#2B3DFF" stroke-width="2.5"/><line x1="13" y1="13" x2="18" y2="13" stroke="#A4A4AE" stroke-width="2.5"/>',
        "free": '<circle cx="12" cy="12" r="9" fill="none" stroke="#2B3DFF" stroke-width="2"/><path d="M9 12h6M12 8v8" stroke="#5A6BFF" stroke-width="2"/>',
        "package": '<rect x="4" y="7" width="16" height="13" rx="2" fill="none" stroke="#5A6BFF" stroke-width="2"/><path d="M4 11h16M9 7V4h6v3" stroke="#2B3DFF" stroke-width="2" fill="none"/>',
        "backup": '<rect x="4" y="4" width="16" height="6" rx="1.5" fill="#2B3DFF"/><rect x="4" y="14" width="16" height="6" rx="1.5" fill="#24242B" stroke="#5A6BFF" stroke-width="1.5"/>',
        "auto": '<polygon points="13,2 5,13 11,13 10,22 19,10 13,10" fill="#2B3DFF"/>',
    }
    for name, body in icon_shapes.items():
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">{body}</svg>\n'
        (ICONS / f"{name}.svg").write_text(svg, encoding="utf-8")


def _draw_grid(draw: ImageDraw.ImageDraw, width: int, height: int, step: int, color: str) -> None:
    for x in range(0, width, step):
        draw.line([(x, 0), (x, height)], fill=color, width=1)
    for y in range(0, height, step):
        draw.line([(0, y), (width, y)], fill=color, width=1)


def _draw_mark(draw: ImageDraw.ImageDraw, x0: int, y0: int, size: int, dark: bool) -> None:
    bg = "#14141A" if dark else "#EAE6DC"
    border = "#24242B" if dark else "#CFCBC1"
    bar = "#F4F2ED" if dark else "#0B0B0E"
    dot = "#5A6BFF" if dark else "#24242B"
    r = max(12, size // 6)
    draw.rounded_rectangle([x0, y0, x0 + size, y0 + size], radius=r, fill=bg, outline=border, width=3)
    bx0 = x0 + int(size * 0.20)
    by0 = y0 + int(size * 0.20)
    bw = int(size * 0.17)
    bh = int(size * 0.60)
    draw.rounded_rectangle([bx0, by0, bx0 + bw, by0 + bh], radius=4, fill=bar)
    px0 = x0 + int(size * 0.44)
    px1 = x0 + int(size * 0.80)
    py0 = y0 + int(size * 0.28)
    py1 = y0 + int(size * 0.72)
    pmid = y0 + int(size * 0.50)
    draw.polygon([(px0, py0), (px1, pmid), (px0, py1)], fill=PALETTE["electric_blue"])
    ds = int(size * 0.12)
    dx = x0 + int(size * 0.68)
    dy = y0 + int(size * 0.20)
    draw.rounded_rectangle([dx, dy, dx + ds, dy + ds], radius=3, fill=dot)


def make_banner(path: Path, width: int, height: int, dark: bool) -> None:
    bg = PALETTE["near_black"] if dark else PALETTE["off_white"]
    fg = PALETTE["off_white"] if dark else PALETTE["near_black"]
    sub = PALETTE["muted"] if dark else "#464652"
    grid = "#15151C" if dark else "#E5E1D8"
    chip_bg = "#171720" if dark else "#E6E2D8"
    chip_border = "#2E2E3A" if dark else "#C9C5BB"

    img = Image.new("RGB", (width, height), bg)
    draw = ImageDraw.Draw(img)
    _draw_grid(draw, width, height, 48, grid)

    # Top accent line
    draw.rectangle([0, 0, width, 6], fill=PALETTE["electric_blue"])

    mark_size = 152 if height <= 400 else 188
    mx = 88
    my = (height - mark_size) // 2
    _draw_mark(draw, mx, my, mark_size, dark=dark)

    tx = mx + mark_size + 48
    ty = my + 6
    f_title = ImageFont.load_default(size=54)
    f_sub = ImageFont.load_default(size=24)
    f_chip = ImageFont.load_default(size=18)

    draw.text((tx, ty), "BLRX STUDIO", fill=fg, font=f_title)
    draw.text((tx, ty + 68), "Evidence-First Video Skills for Antigravity", fill=PALETTE["blue_bright"] if dark else PALETTE["electric_blue"], font=f_sub)
    draw.text((tx, ty + 104), "Router-First  |  Requirements Lock  |  Free-Only  |  100-Pt QA", fill=sub, font=f_sub)

    chips = ["11 SKILLS", "10 STAGES", "9:16 / 16:9 / 4:5", "LOCAL WHISPER + REMOTION + FFMPEG"]
    cx = tx
    cy = ty + 148
    for label in chips:
        bbox = draw.textbbox((0, 0), label, font=f_chip)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        pw, ph = tw + 24, th + 14
        draw.rounded_rectangle([cx, cy, cx + pw, cy + ph], radius=8, fill=chip_bg, outline=chip_border, width=1)
        draw.text((cx + 12, cy + 5), label, fill=fg, font=f_chip)
        cx += pw + 12

    if height >= 600:
        # Extra bottom strip for GitHub 1280x640 social preview
        draw.rectangle([88, height - 110, width - 88, height - 108], fill=chip_border)
        draw.text((88, height - 84), "Zero paid APIs  |  Evidence before claim  |  Never uploads automatically", fill=sub, font=f_sub)

    img.save(path, format="PNG", optimize=True)


def main() -> None:
    write_svgs()
    make_banner(ASSETS / "banner-dark.png", 1280, 360, dark=True)
    make_banner(ASSETS / "banner-light.png", 1280, 360, dark=False)
    make_banner(ASSETS / "social-preview.png", 1280, 640, dark=True)
    for f in sorted(ASSETS.glob("*")):
        if f.is_file():
            print(f"{f.name}: {f.stat().st_size} bytes")


if __name__ == "__main__":
    main()
