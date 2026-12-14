#!/usr/bin/env python3
"""Pass 1 validator for awesome-matsim-datasets.

Checks every YAML record under data/datasets/<category>/<id>.yaml against:
1. schema/dataset.schema.json
2. Filename and directory consistency (<category>/<id>.yaml)
3. Strict deduplication (id, canonical URL, DOI, arXiv ID, Zenodo/Figshare/HF IDs, normalized name)
4. URL hygiene (HTTPS only, no URL shorteners, no homoglyphs or invisible Unicode)
5. Verification tier rules (Tier >= 2 required unless --allow-tier1 is passed)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import urlparse

import jsonschema
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = REPO_ROOT / "schema" / "dataset.schema.json"
DATA_ROOT = REPO_ROOT / "data" / "datasets"

URL_SHORTENERS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "goo.gl",
    "ow.ly",
    "is.gd",
    "buff.ly",
    "rebrand.ly",
    "shorturl.at",
    "rb.gy",
}

VAGUE_SIZES = {
    "large",
    "huge",
    "many",
    "various",
    "several",
    "hundreds",
    "thousands",
    "millions",
    "tbd",
    "unknown",
    "n/a",
}

ARXIV_RE = re.compile(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", re.IGNORECASE)
ZENODO_RE = re.compile(r"zenodo\.org/(?:records?|record)/(\d+)", re.IGNORECASE)
FIGSHARE_RE = re.compile(r"figshare\.com/.*?/(\d{6,})", re.IGNORECASE)
HF_RE = re.compile(r"huggingface\.co/datasets/([^/?#]+/[^/?#]+)", re.IGNORECASE)


def canonical_url(url: str) -> str:
    parsed = urlparse(url.strip())
    host = (parsed.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    path = parsed.path.rstrip("/")
    return f"https://{host}{path}"


def normalize_name(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", name.lower())


def has_suspicious_unicode(text: str) -> bool:
    for ch in text:
        cat = unicodedata.category(ch)
        if cat in ("Cf", "Cs", "Co"):
            return True
        if ord(ch) > 127 and unicodedata.name(ch, "").startswith("CYRILLIC"):
            return True
    return False


def extract_host_key(url: str) -> tuple[str, str] | None:
    if m := ZENODO_RE.search(url):
        return ("zenodo", m.group(1))
    if m := FIGSHARE_RE.search(url):
        return ("figshare", m.group(1))
    if m := HF_RE.search(url):
        return ("huggingface", m.group(1).lower())
    if m := ARXIV_RE.search(url):
        return ("arxiv", m.group(1))
    return None


def load_records(data_root: Path = DATA_ROOT) -> list[tuple[Path, dict]]:
    records: list[tuple[Path, dict]] = []
    if not data_root.exists():
        return records
    for path in sorted(data_root.rglob("*.yaml")):
        raw = path.read_text(encoding="utf-8")
        data = yaml.safe_load(raw)
        records.append((path, data))
    return records


def validate_all(
    data_root: Path = DATA_ROOT,
    schema_path: Path = SCHEMA_PATH,
    allow_tier1: bool = False,
) -> tuple[list[dict], list[str]]:
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema)

    errors: list[str] = []
    valid_records: list[dict] = []

    seen_ids: dict[str, Path] = {}
    seen_names: dict[str, Path] = {}
    seen_urls: dict[str, Path] = {}
    seen_dois: dict[str, Path] = {}
    seen_host_keys: dict[tuple[str, str], Path] = {}

    records = load_records(data_root)
    if not records:
        errors.append(f"No dataset YAML files found under {data_root}")
        return [], errors

    for path, rec in records:
        rel = (
            path.relative_to(REPO_ROOT).as_posix()
            if path.is_relative_to(REPO_ROOT)
            else path.relative_to(data_root).as_posix()
        )
        if not isinstance(rec, dict):
            errors.append(f"{rel}: YAML root must be a mapping")
            continue

        # 1. JSON Schema validation
        schema_errs = sorted(validator.iter_errors(rec), key=lambda e: list(e.path))
        if schema_errs:
            for err in schema_errs:
                loc = ".".join(str(p) for p in err.path) or "<root>"
                errors.append(f"{rel}: schema error at {loc}: {err.message}")
            continue

        # 2. Path / slug / category parity
        expected_stem = rec["id"]
        expected_cat = rec["category"]
        if path.stem != expected_stem:
            errors.append(f"{rel}: filename stem '{path.stem}' != id '{expected_stem}'")
        if path.parent.name != expected_cat:
            errors.append(
                f"{rel}: parent folder '{path.parent.name}' != category '{expected_cat}'"
            )

        # 3. URL hygiene & suspicious Unicode check
        for field in ("data_url", "paper_url", "code_url"):
            val = rec.get(field)
            if not val:
                continue
            if has_suspicious_unicode(val):
                errors.append(f"{rel}: {field} contains suspicious or invisible Unicode")
            parsed = urlparse(val)
            host = (parsed.hostname or "").lower()
            if parsed.scheme != "https" or not host:
                errors.append(f"{rel}: {field} must be a valid https:// URL")
            if host in URL_SHORTENERS or any(host.endswith("." + s) for s in URL_SHORTENERS):
                errors.append(f"{rel}: {field} uses banned URL shortener '{host}'")

        if has_suspicious_unicode(rec["name"]) or has_suspicious_unicode(rec["summary"]):
            errors.append(f"{rel}: name or summary contains suspicious Unicode characters")

        # 4. Size quality check
        size_display = rec["size"]["display"].strip().lower()
        if size_display in VAGUE_SIZES:
            errors.append(
                f"{rel}: size.display '{rec['size']['display']}' is too vague; give a concrete count or 'Not stated'"
            )

        # 5. Access / caveat consistency
        access = rec["access"]
        caveats_joined = " ".join(rec.get("caveats") or []).lower()
        if access == "non-commercial" and not any(
            k in caveats_joined for k in ("non-commercial", "nc", "academic")
        ):
            errors.append(f"{rel}: access='non-commercial' must state the restriction in caveats")
        if access == "open-registration" and not any(
            k in caveats_joined for k in ("login", "register", "registration", "account", "api key")
        ):
            errors.append(
                f"{rel}: access='open-registration' must mention login/registration/API key in caveats"
            )

        # 6. Verification tier rules
        ver = rec["verification"]
        tier = ver["tier"]
        checks = set(ver["checks"])
        if not allow_tier1 and tier < 2:
            errors.append(f"{rel}: verification.tier={tier} is below minimum Tier 2 for main")
        if tier >= 2 and "paper-cross-checked" not in checks and rec.get("paper_url"):
            errors.append(f"{rel}: Tier >= 2 with paper_url must include 'paper-cross-checked'")
        if tier == 3 and "sample-parsed" not in checks:
            errors.append(f"{rel}: Tier 3 entries must include 'sample-parsed' in verification.checks")

        # 7. Strict deduplication
        rid = rec["id"]
        if rid in seen_ids:
            errors.append(f"{rel}: duplicate id '{rid}' (already in {seen_ids[rid]})")
        else:
            seen_ids[rid] = path

        nname = normalize_name(rec["name"])
        if nname in seen_names:
            errors.append(f"{rel}: duplicate normalized name '{rec['name']}' (already in {seen_names[nname]})")
        else:
            seen_names[nname] = path

        curl = canonical_url(rec["data_url"])
        if curl in seen_urls:
            errors.append(f"{rel}: duplicate data_url '{curl}' (already in {seen_urls[curl]})")
        else:
            seen_urls[curl] = path

        if doi := rec.get("doi"):
            ndoi = doi.strip().lower()
            if ndoi in seen_dois:
                errors.append(f"{rel}: duplicate doi '{ndoi}' (already in {seen_dois[ndoi]})")
            else:
                seen_dois[ndoi] = path

        if hk := extract_host_key(rec["data_url"]):
            if hk in seen_host_keys:
                errors.append(
                    f"{rel}: duplicate {hk[0]} record '{hk[1]}' (already in {seen_host_keys[hk]})"
                )
            else:
                seen_host_keys[hk] = path

        valid_records.append(rec)

    return valid_records, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate awesome-matsim-datasets YAML records.")
    parser.add_argument(
        "--allow-tier1",
        action="store_true",
        help="Allow Tier 1 staging entries (default requires Tier >= 2).",
    )
    args = parser.parse_args()

    records, errors = validate_all(allow_tier1=args.allow_tier1)
    if errors:
        print(f"FAIL: {len(errors)} validation error(s):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"OK: validated {len(records)} dataset record(s) with 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
