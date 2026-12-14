#!/usr/bin/env python3
"""Compose the 1200x630 GitHub social preview / OG card from Nano Banana 3 art + crisp code typography."""

from __future__ import annotations

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
PANEL_PATH = REPO_ROOT / "assets" / "art" / "og-panel.jpg"
OUT_PATH = REPO_ROOT / "assets" / "og-card.png"

# Editorial palette tokens (from design-presets / editorial.css)
PAPER = (245, 243, 234)       # #f5f3ea
INK = (20, 59, 53)            # #143b35
FOREST = (23, 63, 53)         # #173f35
MUTED = (83, 102, 94)         # #53665e
SAGE_TEXT = (78, 112, 89)     # #4e7059
SAGE = (140, 166, 140)        # #8ca68c
RULE = (216, 222, 212)        # #d8ded4
TINT = (232, 237, 227)        # #e8ede3


def load_font(candidates: list[str], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in candidates:
        p = Path(path)
        if p.exists():
            return ImageFont.truetype(str(p), size=size)
    return ImageFont.load_default()


def draw_mark(draw: ImageDraw.ImageDraw, x0: int, y0: int, scale: float = 0.22) -> None:
    def pt(x: float, y: float) -> tuple[float, float]:
        return (x0 + x * scale, y0 + y * scale)

    poly = [pt(128, 34), pt(206, 79), pt(206, 177), pt(128, 222), pt(50, 177), pt(50, 79)]
    w = max(2, int(round(12 * scale)))
    draw.polygon(poly, outline=FOREST, width=w)
    center = pt(128, 128)
    for target in (pt(128, 34), pt(206, 177), pt(50, 177)):
        draw.line([target, center], fill=FOREST, width=w)
    r = max(3, int(round(16 * scale)))
    draw.ellipse([center[0] - r, center[1] - r, center[0] + r, center[1] + r], fill=FOREST)
    nr = max(2, int(round(10 * scale)))
    for node in (pt(128, 34), pt(206, 177), pt(50, 177)):
        draw.ellipse(
            [node[0] - nr, node[1] - nr, node[0] + nr, node[1] + nr],
            fill=PAPER,
            outline=FOREST,
            width=max(1, int(round(7 * scale))),
        )


def main() -> int:
    W, H = 1200, 630
    PANEL_X = 810
    PANEL_W = W - PANEL_X

    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Paste Nano Banana 3 deep forest-green art panel on the right
    panel = Image.open(PANEL_PATH).convert("RGB")
    pw, ph = panel.size
    target_ratio = PANEL_W / H
    src_ratio = pw / ph
    if src_ratio > target_ratio:
        new_w = int(ph * target_ratio)
        left = (pw - new_w) // 2
        panel = panel.crop((left, 0, left + new_w, ph))
    else:
        new_h = int(pw / target_ratio)
        top = (ph - new_h) // 2
        panel = panel.crop((0, top, pw, top + new_h))
    panel = panel.resize((PANEL_W, H), Image.Resampling.LANCZOS)
    img.paste(panel, (PANEL_X, 0))

    # Fonts (Windows + Linux fallbacks)
    serif_paths = [
        r"C:\Windows\Fonts\georgia.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    ]
    sans_paths = [
        r"C:\Windows\Fonts\segoeui.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    sans_bold_paths = [
        r"C:\Windows\Fonts\segoeuib.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]
    mono_paths = [
        r"C:\Windows\Fonts\consola.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    ]

    f_wordmark = load_font(sans_bold_paths, 22)
    f_eyebrow = load_font(mono_paths, 15)
    f_title = load_font(serif_paths, 58)
    f_sub = load_font(sans_paths, 21)
    f_chip = load_font(mono_paths, 13)
    f_author = load_font(sans_paths, 18)
    f_domain = load_font(mono_paths, 15)

    # Top brand mark + wordmark
    draw_mark(draw, 58, 44, scale=0.22)
    draw.text((128, 57), "awesome-matsim-datasets", fill=INK, font=f_wordmark)

    # Hairline rule
    draw.line([(64, 128), (754, 128)], fill=RULE, width=2)

    # Eyebrow
    draw.text((64, 160), "VERIFIED MULTISCALE MATERIALS SIMULATION CATALOG", fill=SAGE_TEXT, font=f_eyebrow)

    # Editorial serif headline (2 clean lines)
    draw.text((64, 206), "Materials simulation", fill=INK, font=f_title)
    draw.text((64, 272), "datasets, verified.", fill=SAGE_TEXT, font=f_title)

    # Subtitle
    draw.text(
        (64, 362),
        "DFT, MLIPs, molecular dynamics, phase-field, continuum FEM,",
        fill=MUTED,
        font=f_sub,
    )
    draw.text(
        (64, 392),
        "multiphysics, and experimental validation benchmarks.",
        fill=MUTED,
        font=f_sub,
    )

    # Tag chips
    chips = ["SCHEMA-VALIDATED", "3-PASS VERIFIED", "9 PHYSICS SCALES", "JSON + SKILL"]
    cx = 64
    cy = 446
    for label in chips:
        bbox = draw.textbbox((0, 0), label, font=f_chip)
        tw = bbox[2] - bbox[0]
        bw = tw + 22
        draw.rounded_rectangle([cx, cy, cx + bw, cy + 30], radius=4, fill=TINT, outline=RULE, width=1)
        draw.text((cx + 11, cy + 7), label, fill=SAGE_TEXT, font=f_chip)
        cx += bw + 10

    # Footer attribution
    draw.line([(64, 526), (754, 526)], fill=RULE, width=1)
    draw.text((64, 546), "Hesham Salama", fill=INK, font=f_author)
    draw.text((64, 574), "github.com/HeshamFS/awesome-matsim-datasets", fill=MUTED, font=f_domain)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT_PATH, format="PNG", optimize=True)
    print(f"Wrote {OUT_PATH} ({W}x{H})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
