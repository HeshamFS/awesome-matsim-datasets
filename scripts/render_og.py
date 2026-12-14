#!/usr/bin/env python3
"""Render the shared MatSim identity, README banners and 1200 x 630 social card."""

from __future__ import annotations

import base64
import io
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
ASSETS = ROOT / "assets"
# A unit cell sliced into three planes. Coordinates shared by SVG and Pillow.
PLANES = [
    [(24, 1), (47, 13), (37, 18), (24, 11), (11, 18), (1, 13)],
    [(24, 16), (33, 21), (24, 26), (15, 21)],
    [(1, 19), (24, 31), (47, 19), (47, 26), (24, 38), (1, 26)],
    [(1, 31), (24, 43), (47, 31), (47, 38), (24, 50), (1, 38)],
]
LIGHT = ["#3785ff", "#0e3899", "#185af1", "#103ba9"]
DARK = ["#a6d9ff", "#f1f7ff", "#679eff", "#3879ff"]


def mark(colors: list[str]) -> str:
    paths = []
    for plane, color in zip(PLANES, colors):
        points = " ".join(f"{x},{y}" for x, y in plane)
        paths.append(f'<polygon points="{points}" fill="{color}"/>')
    return "\n".join(paths)


def banner(dark: bool, model: Image.Image) -> str:
    paper, ink, blue = (
        ("#122444", "#f2f6ff", "#82b0ff") if dark else ("#edf4ff", "#101c34", LIGHT[2])
    )
    stream = io.BytesIO()
    model.resize((962, 780), Image.Resampling.LANCZOS).save(stream, "PNG", optimize=True)
    data = base64.b64encode(stream.getvalue()).decode("ascii")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
  viewBox="0 0 1200 348" role="img" aria-label="MatSim Datasets — Verified multiscale materials simulation datasets">
  <defs>
    <clipPath id="frame"><rect width="1200" height="348"/></clipPath>
    <pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse">
      <circle cx="9" cy="9" r="1" fill="{blue}" opacity=".21"/>
    </pattern>
  </defs>
  <rect width="1200" height="348" fill="{paper}"/>
  <rect x="630" width="570" height="348" fill="url(#dots)"/>
  <image clip-path="url(#frame)" x="568" y="-102" width="680" height="552" xlink:href="data:image/png;base64,{data}"/>
  <g transform="translate(52 42) scale(.8)">{mark(DARK if dark else LIGHT)}</g>
  <g font-family="Manrope,Segoe UI,Helvetica,Arial,sans-serif" fill="{ink}" font-weight="700">
    <text x="102" y="71" font-size="25" letter-spacing="-1">MatSim Datasets</text>
    <text x="50" y="168" font-size="58" letter-spacing="-2.5">Materials simulation</text>
    <text x="50" y="231" font-size="58" letter-spacing="-2.5" fill="{blue}">datasets</text>
    <text x="52" y="297" font-size="21" font-weight="500">Verified multiscale data for research and engineering</text>
  </g>
</svg>
"""


def social_card(model: Image.Image) -> Image.Image:
    image = Image.new("RGB", (2400, 1260), "#edf4ff")
    draw = ImageDraw.Draw(image)
    for x in range(1200, 2400, 40):
        for y in range(20, 1260, 40):
            draw.ellipse((x - 2, y - 2, x + 2, y + 2), fill="#c6d9f9")
    image.paste(model, (1250, 32), model)
    for plane, color in zip(PLANES, LIGHT):
        draw.polygon([(116 + 2 * x, 114 + 2 * y) for x, y in plane], fill=color)

    def text(x, y, value, size, weight, color="#101c34"):
        font = ImageFont.truetype(str(SITE / "fonts" / "Manrope.ttf"), size * 2)
        font.set_variation_by_axes([weight])
        draw.text((2 * x, 2 * y), value, font=font, fill=color, anchor="lt")

    text(120, 71, "MatSim Datasets", 28, 800)
    text(56, 203, "Materials simulation", 59, 800)
    text(56, 276, "datasets", 59, 800, LIGHT[2])
    text(58, 386, "Verified multiscale data for research", 26, 550)
    text(58, 425, "and engineering", 26, 550)
    text(58, 549, "github.com/HeshamFS/awesome-matsim-datasets", 19, 650, "#415778")
    return image.resize((1200, 630), Image.Resampling.LANCZOS)


def main() -> None:
    with Image.open(SITE / "figures" / "lattice.webp") as source:
        model = source.convert("RGBA")
    card = social_card(model)
    for folder in (ASSETS, SITE):
        card.save(folder / "og-card.png", optimize=True)
        for file, colors in [("mark", LIGHT), ("mark-dark", DARK), ("favicon", LIGHT)]:
            svg = (
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 51">\n'
                f"{mark(colors)}\n</svg>\n"
            )
            (folder / f"{file}.svg").write_text(svg, encoding="utf-8", newline="\n")
    for mode in ("light", "dark"):
        (ASSETS / f"banner-{mode}.svg").write_text(
            banner(mode == "dark", model), encoding="utf-8", newline="\n"
        )
    print("Rendered marks, banners and social cards (1200x630).")


if __name__ == "__main__":
    main()
