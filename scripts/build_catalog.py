#!/usr/bin/env python3
"""Deterministic catalog builder for awesome-matsim-datasets.

Reads verified YAML files under data/datasets/ and generates:
  - README.md
  - assets/coverage.svg (Okabe-Ito scientific bar chart of real counts)
  - catalog/datasets.json
  - catalog/datasets.csv
  - catalog/llms.txt
  - catalog/llms-full.txt
  - site/data/datasets.json

Run with --check in CI to fail if any generated file is out of sync.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from collections import Counter
from pathlib import Path

from validate import REPO_ROOT, validate_all

CATEGORIES = [
    (
        "electronic-dft",
        "Electronic Structure & DFT",
        "Bulk crystals, surfaces, defects, 2D materials, phonons, band structures, and catalysis computed from first principles.",
    ),
    (
        "mlip-atomistic",
        "MLIP Training Corpora & Atomistic Benchmarks",
        "Energy, force, and virial stress datasets and benchmarks for training and testing machine-learning interatomic potentials.",
    ),
    (
        "md-polymers-soft-matter",
        "Molecular Dynamics, Polymers & Soft Matter",
        "Atomistic and coarse-grained trajectories, transport and thermal properties, polymers, electrolytes, and force-field benchmarks.",
    ),
    (
        "microstructure-phase-field",
        "Microstructure, Phase-Field & Crystal Plasticity",
        "Grain growth, solidification, spinodal decomposition, phase-field benchmarks, EBSD, and 3D microstructure volumes.",
    ),
    (
        "continuum-fem-mechanics",
        "Continuum Mechanics, FEM, Constitutive Models & Fracture",
        "Stress-strain histories, elastoplasticity, hyperelasticity, RVE homogenization, fracture, and composite mechanics.",
    ),
    (
        "multiphysics-cfd-process",
        "Multiphysics, CFD, Heat/Mass Transfer & Process Simulation",
        "PDE surrogate benchmarks, coupled thermal-fluid simulations, and manufacturing process datasets.",
    ),
    (
        "experimental-validation",
        "Experimental Validation & Characterization Benchmarks",
        "Diffraction, microscopy, spectroscopy, thermochemistry, and mechanical testing benchmarks for validating simulations.",
    ),
    (
        "apis-platforms-standards",
        "Programmatic APIs, Federation Standards & Live Databases",
        "Query APIs, federated standards (OPTIMADE), and continuously updated simulation platforms.",
    ),
    (
        "agents-llm-benchmarks",
        "AI Agents, Scientific LLM & Multimodal Simulation Benchmarks",
        "Evaluations and datasets for scientific reasoning, tool use, and simulation workflows.",
    ),
]

# Okabe-Ito color-vision-safe series (from design-presets / scientific.css)
OKABE_ITO = [
    "#0072b2",
    "#009e73",
    "#e69f00",
    "#56b4e9",
    "#d55e00",
    "#cc79a7",
    "#2e6b66",
    "#173f35",
    "#785200",
]

ACCESS_LABELS = {
    "open-direct": "Open (direct)",
    "open-registration": "Open (registration)",
    "non-commercial": "Non-commercial",
    "subset-open": "Public subset",
    "proprietary": "Proprietary",
}


def xml_escape(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def render_coverage_svg(records: list[dict]) -> str:
    counts = Counter(r["category"] for r in records)
    tier_counts = Counter(r["verification"]["tier"] for r in records)
    max_count = max(counts.values()) if counts else 1

    width = 960
    left_label_x = 24
    bar_x = 340
    bar_max_w = 530
    row_h = 34
    top_y = 76
    height = top_y + len(CATEGORIES) * row_h + 62

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" fill="none" role="img" aria-label="Verified dataset coverage by physics scale">',
        f'  <rect width="{width}" height="{height}" rx="10" fill="#fcfaf4" stroke="#d8ded4" stroke-width="1.2" />',
        '  <text x="24" y="34" fill="#143b35" font-family="Arimo, Helvetica, Arial, sans-serif" font-size="16" font-weight="600">Verified Dataset Coverage by Simulation Scale</text>',
        f'  <text x="24" y="54" fill="#53665e" font-family="Arimo, Helvetica, Arial, sans-serif" font-size="12">Total verified records: {len(records)}  |  Tier 3 (sample-parsed): {tier_counts.get(3, 0)}  |  Tier 2 (paper + API cross-checked): {tier_counts.get(2, 0)}</text>',
        f'  <line x1="24" y1="64" x2="{width - 24}" y2="64" stroke="#d8ded4" stroke-width="1" />',
    ]

    for idx, (cat_id, cat_title, _) in enumerate(CATEGORIES):
        y = top_y + idx * row_h
        cnt = counts.get(cat_id, 0)
        bar_w = int(round((cnt / max_count) * bar_max_w)) if cnt > 0 else 0
        color = OKABE_ITO[idx % len(OKABE_ITO)]
        short_label = cat_title.split("&")[0].strip() if len(cat_title) > 40 else cat_title
        if len(cat_title) <= 44:
            short_label = cat_title
        lines.append(
            f'  <text x="{left_label_x}" y="{y + 18}" fill="#143b35" font-family="Arimo, Helvetica, Arial, sans-serif" font-size="12.5">{xml_escape(short_label)}</text>'
        )
        lines.append(
            f'  <rect x="{bar_x}" y="{y + 5}" width="{bar_max_w}" height="18" rx="4" fill="#efece4" />'
        )
        if bar_w > 0:
            lines.append(
                f'  <rect x="{bar_x}" y="{y + 5}" width="{max(bar_w, 8)}" height="18" rx="4" fill="{color}" />'
            )
        lines.append(
            f'  <text x="{bar_x + bar_max_w + 14}" y="{y + 18}" fill="#143b35" font-family="Liberation Mono, Consolas, monospace" font-size="12.5" font-weight="600">{cnt}</text>'
        )

    footer_y = top_y + len(CATEGORIES) * row_h + 26
    lines.append(
        f'  <line x1="24" y1="{footer_y - 16}" x2="{width - 24}" y2="{footer_y - 16}" stroke="#d8ded4" stroke-width="1" />'
    )
    lines.append(
        f'  <text x="24" y="{footer_y + 4}" fill="#53665e" font-family="Liberation Mono, Consolas, monospace" font-size="10.5">Auto-generated from data/datasets/*.yaml by scripts/build_catalog.py (Okabe-Ito palette). Zero invented metrics.</text>'
    )
    lines.append("</svg>\n")
    return "\n".join(lines)


def md_escape(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def render_readme(records: list[dict]) -> str:
    by_cat: dict[str, list[dict]] = {cid: [] for cid, _, _ in CATEGORIES}
    for r in records:
        by_cat[r["category"]].append(r)
    for cid in by_cat:
        by_cat[cid].sort(key=lambda r: r["name"].lower())

    tier_counts = Counter(r["verification"]["tier"] for r in records)
    open_direct = sum(1 for r in records if r["access"] == "open-direct")

    lines = [
        '<p align="center">',
        "  <picture>",
        '    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg" />',
        '    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg" />',
        '    <img src="assets/banner-light.svg" alt="awesome-matsim-datasets" width="100%" />',
        "  </picture>",
        "</p>",
        "",
        '<p align="center">',
        '  <a href="https://heshamfs.github.io/awesome-matsim-datasets/">Interactive Explorer</a> &middot;',
        '  <a href="catalog/datasets.json">JSON Catalog</a> &middot;',
        '  <a href="catalog/datasets.csv">CSV Export</a> &middot;',
        '  <a href="catalog/llms.txt">llms.txt</a> &middot;',
        '  <a href="SKILL.md">Agent Skill</a> &middot;',
        '  <a href="CONTRIBUTING.md">Contribute</a>',
        "</p>",
        "",
        f"A continuously verified, machine-readable catalog of **{len(records)} multiscale datasets** for computational materials science and simulation, spanning electronic structure (DFT) and MLIP corpora through phase-field, continuum FEM, multiphysics, and experimental validation benchmarks.",
        "",
        "Unlike static hand-edited Markdown tables, every entry lives in its own schema-validated YAML file under `data/datasets/`, passes automated host-API and paper cross-checks before merge, and builds this `README.md`, `catalog/datasets.json`, `catalog/datasets.csv`, `catalog/llms.txt`, and the interactive GitHub Pages explorer automatically.",
        "",
        "## At a Glance",
        "",
        "| Metric | Count |",
        "|---|---:|",
        f"| Verified datasets | **{len(records)}** |",
        f"| Physics scales / sections | **{len(CATEGORIES)}** |",
        f"| Direct open download (no login) | **{open_direct}** |",
        f"| Tier 3 (sample download & parse verified) | **{tier_counts.get(3, 0)}** |",
        f"| Tier 2 (live host API + paper cross-verified) | **{tier_counts.get(2, 0)}** |",
        "",
        '<p align="center">',
        '  <img src="assets/coverage.svg" alt="Verified dataset coverage by simulation scale" width="100%" />',
        "</p>",
        "",
        "## Verification Standard",
        "",
        "Every entry placed on `main` passes a multi-stage verification pipeline:",
        "",
        "1. **Pass 1 (Schema, Deduplication & Hygiene):** Validated against [`schema/dataset.schema.json`](schema/dataset.schema.json) via `scripts/validate.py` (no blank formats/sizes/licenses, no duplicate URLs/DOIs/record IDs, HTTPS-only, no URL shorteners).",
        "2. **Pass 2 (Live Host API & Provenance Check):** Verified live via `scripts/verify_sources.py` against Zenodo, Figshare, Hugging Face Hub, GitHub, Crossref/DOI, DataCite, and arXiv APIs.",
        "3. **Pass 3 (Independent Scientific Cross-Check):** Methods, observables, license terms, and caveats (such as MLIP-relaxed vs. DFT or non-commercial restrictions) are checked directly against the primary paper and data manifest.",
        "",
        "**Verification tiers:** `T2` = Pass 1 + Pass 2 + independent paper/manifest audit (minimum bar for `main`). `T3` = `T2` plus sample file download/parse verification with a Python loader snippet.",
        "",
        "## Contents",
        "",
    ]

    for idx, (cat_id, cat_title, _) in enumerate(CATEGORIES, start=1):
        anchor = (
            f"{idx}-"
            + cat_title.lower()
            .replace("&", "")
            .replace(",", "")
            .replace("/", "")
            .replace("  ", " ")
            .replace(" ", "-")
        )
        while "--" in anchor:
            anchor = anchor.replace("--", "-")
        cnt = len(by_cat[cat_id])
        lines.append(f"- [{idx}. {cat_title}](#{anchor}) ({cnt})")

    lines.extend(
        [
            "- [Use Programmatically or with AI Agents](#use-programmatically-or-with-ai-agents)",
            "- [Contributing](#contributing)",
            "- [Citation & License](#citation--license)",
            "",
        ]
    )

    for idx, (cat_id, cat_title, cat_desc) in enumerate(CATEGORIES, start=1):
        items = by_cat[cat_id]
        lines.append(f"## {idx}. {cat_title}")
        lines.append("")
        lines.append(cat_desc)
        lines.append("")
        lines.append(
            "| Dataset | Method | Observables | Size | Formats | Access & License | Links | Tier |"
        )
        lines.append("|---|---|---|---|---|---|---|---|")
        for r in items:
            methods = ", ".join(r["physics_method"])
            obs = ", ".join(r["observables"][:4])
            fmts = ", ".join(r["formats"])
            acc = f"{ACCESS_LABELS[r['access']]} (`{r['license']}`)"
            links = [f"[Data]({r['data_url']})"]
            if r.get("paper_url"):
                links.append(f"[Paper]({r['paper_url']})")
            if r.get("code_url"):
                links.append(f"[Code]({r['code_url']})")
            caveat_note = ""
            if r.get("caveats"):
                caveat_note = f" *Note: {md_escape(r['caveats'][0])}*"
            name_cell = f"**[{md_escape(r['name'])}]({r['data_url']})**<br>{md_escape(r['summary'])}{caveat_note}"
            tier_badge = f"`T{r['verification']['tier']}`"
            lines.append(
                f"| {name_cell} | {md_escape(methods)} | {md_escape(obs)} | {md_escape(r['size']['display'])} | {md_escape(fmts)} | {acc} | {' / '.join(links)} | {tier_badge} |"
            )
        lines.append("")

    lines.extend(
        [
            "## Use Programmatically or with AI Agents",
            "",
            "- **Interactive Explorer:** Browse and filter by scale, physics method, observables, format, license, and open-direct access at https://heshamfs.github.io/awesome-matsim-datasets/.",
            "- **Python / DuckDB:** Download [`catalog/datasets.json`](catalog/datasets.json) or [`catalog/datasets.csv`](catalog/datasets.csv) directly.",
            "- **AI Coding Agents:** Load [`SKILL.md`](SKILL.md) (works with Claude Code, Codex, Antigravity, Cursor, and Gemini CLI) or point your agent to [`catalog/llms.txt`](catalog/llms.txt). Pairs directly with [`HeshamFS/materials-simulation-skills`](https://github.com/HeshamFS/materials-simulation-skills).",
            "",
            "```bash",
            "# Validate schema, deduplication, and hygiene locally",
            "python scripts/validate.py",
            "",
            "# Run live URL + host API provenance verification",
            "python scripts/verify_sources.py",
            "",
            "# Rebuild README, JSON/CSV/llms.txt exports, and coverage.svg",
            "python scripts/build_catalog.py",
            "```",
            "",
            "## Contributing",
            "",
            "Contributions are welcome and merge-conflict free. Each dataset lives in its own file under `data/datasets/<category>/<slug>.yaml`. See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the schema fields, verification checklist, and PR workflow, or open a dataset suggestion via the [Suggest a Dataset](https://github.com/HeshamFS/awesome-matsim-datasets/issues/new?template=suggest-dataset.yml) issue form.",
            "",
            "## Citation & License",
            "",
            "- **Code, schemas, and explorer:** Apache-2.0 ([`LICENSE`](LICENSE)).",
            "- **Curated dataset metadata and catalog exports:** CC-BY-4.0 ([`LICENSE-DATA`](LICENSE-DATA)).",
            "- **Upstream datasets:** Each listed dataset retains its own declared license.",
            "",
            "```bibtex",
            "@misc{salama2026awesomematsimdatasets,",
            "  author       = {Hesham Salama},",
            "  title        = {awesome-matsim-datasets: Verified Multiscale Datasets for Materials Simulation},",
            "  year         = {2026},",
            "  publisher    = {GitHub},",
            "  url          = {https://github.com/HeshamFS/awesome-matsim-datasets}",
            "}",
            "```",
            "",
        ]
    )
    return "\n".join(lines)


def render_csv(records: list[dict]) -> str:
    buf = io.StringIO()
    cols = [
        "id",
        "name",
        "category",
        "scale",
        "modality",
        "summary",
        "physics_method",
        "observables",
        "size_display",
        "size_records",
        "size_unit",
        "formats",
        "access",
        "license",
        "data_url",
        "paper_url",
        "code_url",
        "doi",
        "release_date",
        "authors_or_org",
        "caveats",
        "verification_tier",
        "last_verified",
    ]
    writer = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n")
    writer.writeheader()
    for r in records:
        writer.writerow(
            {
                "id": r["id"],
                "name": r["name"],
                "category": r["category"],
                "scale": r["scale"],
                "modality": r["modality"],
                "summary": r["summary"],
                "physics_method": "; ".join(r["physics_method"]),
                "observables": "; ".join(r["observables"]),
                "size_display": r["size"]["display"],
                "size_records": r["size"].get("records") or "",
                "size_unit": r["size"].get("unit") or "",
                "formats": "; ".join(r["formats"]),
                "access": r["access"],
                "license": r["license"],
                "data_url": r["data_url"],
                "paper_url": r.get("paper_url") or "",
                "code_url": r.get("code_url") or "",
                "doi": r.get("doi") or "",
                "release_date": r["release_date"],
                "authors_or_org": r.get("authors_or_org") or "",
                "caveats": " | ".join(r.get("caveats") or []),
                "verification_tier": r["verification"]["tier"],
                "last_verified": r["verification"]["last_verified"],
            }
        )
    return buf.getvalue()


def render_llms_txt(records: list[dict], full: bool = False) -> str:
    lines = [
        "# awesome-matsim-datasets",
        "",
        "> Continuously verified multiscale datasets for computational materials science and simulation.",
        "",
        f"Total verified datasets: {len(records)}",
        "Repository: https://github.com/HeshamFS/awesome-matsim-datasets",
        "Explorer: https://heshamfs.github.io/awesome-matsim-datasets/",
        "Machine-readable JSON: https://raw.githubusercontent.com/HeshamFS/awesome-matsim-datasets/main/catalog/datasets.json",
        "",
    ]
    cat_titles = {cid: title for cid, title, _ in CATEGORIES}
    by_cat: dict[str, list[dict]] = {cid: [] for cid, _, _ in CATEGORIES}
    for r in records:
        by_cat[r["category"]].append(r)

    for cid, title, _ in CATEGORIES:
        lines.append(f"## {title}")
        lines.append("")
        for r in sorted(by_cat[cid], key=lambda x: x["name"].lower()):
            if not full:
                lines.append(
                    f"- [{r['name']}]({r['data_url']}): {r['summary']} "
                    f"[{', '.join(r['physics_method'])}; {', '.join(r['formats'])}; {r['license']}; Tier {r['verification']['tier']}]"
                )
            else:
                lines.append(f"### {r['name']} (`{r['id']}`)")
                lines.append(f"- Category: {cat_titles[r['category']]} | Scale: {r['scale']} | Modality: {r['modality']}")
                lines.append(f"- Summary: {r['summary']}")
                lines.append(f"- Methods: {', '.join(r['physics_method'])}")
                lines.append(f"- Observables: {', '.join(r['observables'])}")
                lines.append(f"- Size: {r['size']['display']} | Formats: {', '.join(r['formats'])}")
                lines.append(f"- Access: {r['access']} | License: {r['license']} | Released: {r['release_date']}")
                lines.append(f"- Data URL: {r['data_url']}")
                if r.get("paper_url"):
                    lines.append(f"- Paper URL: {r['paper_url']}")
                if r.get("caveats"):
                    lines.append(f"- Caveats: {' | '.join(r['caveats'])}")
                lines.append(
                    f"- Verification: Tier {r['verification']['tier']} (verified {r['verification']['last_verified']})"
                )
                lines.append("")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def build_outputs(records: list[dict]) -> dict[Path, str]:
    sorted_records = sorted(records, key=lambda r: (r["category"], r["name"].lower()))
    payload = {
        "schema_version": "1.0.0",
        "repository": "https://github.com/HeshamFS/awesome-matsim-datasets",
        "count": len(sorted_records),
        "categories": [
            {"id": cid, "title": title, "description": desc}
            for cid, title, desc in CATEGORIES
        ],
        "datasets": sorted_records,
    }
    json_text = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    return {
        REPO_ROOT / "README.md": render_readme(sorted_records),
        REPO_ROOT / "assets" / "coverage.svg": render_coverage_svg(sorted_records),
        REPO_ROOT / "catalog" / "datasets.json": json_text,
        REPO_ROOT / "catalog" / "datasets.csv": render_csv(sorted_records),
        REPO_ROOT / "catalog" / "llms.txt": render_llms_txt(sorted_records, full=False),
        REPO_ROOT / "catalog" / "llms-full.txt": render_llms_txt(sorted_records, full=True),
        REPO_ROOT / "site" / "data" / "datasets.json": json_text,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build README, exports, and coverage chart.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit non-zero if any generated file differs from disk.",
    )
    args = parser.parse_args()

    records, errors = validate_all()
    if errors:
        print("Validation failed before build:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    outputs = build_outputs(records)
    drifted: list[str] = []
    for path, content in outputs.items():
        if args.check:
            existing = path.read_text(encoding="utf-8") if path.exists() else None
            if existing != content:
                drifted.append(path.relative_to(REPO_ROOT).as_posix())
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")

    if args.check:
        if drifted:
            print("FAIL: generated files out of sync (run `python scripts/build_catalog.py`):", file=sys.stderr)
            for p in drifted:
                print(f"  - {p}", file=sys.stderr)
            return 1
        print(f"OK: all {len(outputs)} generated files are in sync.")
        return 0

    print(f"Built {len(outputs)} generated artifacts for {len(records)} verified datasets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
