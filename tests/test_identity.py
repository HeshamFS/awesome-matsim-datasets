"""Check the visual assets shipped to GitHub and the standalone static explorer."""

from collections import Counter
import json
from pathlib import Path
from xml.etree import ElementTree

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
SITE = ROOT / "site"
SVG = "{http://www.w3.org/2000/svg}"


def test_identity_copies_and_dimensions():
    for name in ("mark.svg", "mark-dark.svg", "favicon.svg", "og-card.png"):
        assert (ASSETS / name).read_bytes() == (SITE / name).read_bytes()
    with Image.open(ASSETS / "og-card.png") as image:
        assert image.size == (1200, 630)
        image.verify()
    for path in ASSETS.glob("*.svg"):
        assert ElementTree.parse(path).getroot().tag == SVG + "svg"


def test_explorer_art_and_coverage_match_domains():
    catalog = json.loads((SITE / "data/datasets.json").read_text(encoding="utf-8"))
    counts = Counter(d["category"] for d in catalog["datasets"])
    chart = ElementTree.parse(ASSETS / "coverage.svg")
    labels = [node.text for node in chart.iter(SVG + "text")]
    for domain in catalog["categories"]:
        key = domain["id"]
        with Image.open(SITE / "figures" / f"{key}.webp") as image:
            image.load()
        index = labels.index(domain["title"])
        assert int(labels[index + 1]) == counts[key]
