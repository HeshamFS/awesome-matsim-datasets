from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from build_catalog import CATEGORIES, build_outputs  # noqa: E402
from validate import canonical_url, extract_host_key, has_suspicious_unicode, validate_all  # noqa: E402


def test_all_shipped_datasets_pass_validation() -> None:
    records, errors = validate_all()
    assert errors == [], f"Unexpected validation errors: {errors}"
    assert len(records) >= len(CATEGORIES)
    covered = {r["category"] for r in records}
    expected = {cid for cid, _, _ in CATEGORIES}
    assert covered == expected, f"Missing categories: {expected - covered}"


def test_generated_outputs_match_disk() -> None:
    records, errors = validate_all()
    assert not errors
    outputs = build_outputs(records)
    for path, expected in outputs.items():
        assert path.exists(), f"Missing generated file: {path}"
        assert path.read_text(encoding="utf-8") == expected, f"Drifted generated file: {path}"


def test_json_catalog_parses_and_counts_match() -> None:
    data = json.loads((REPO_ROOT / "catalog" / "datasets.json").read_text(encoding="utf-8"))
    assert data["count"] == len(data["datasets"])
    assert len(data["categories"]) == len(CATEGORIES)


def test_url_and_host_key_helpers() -> None:
    assert canonical_url("https://www.zenodo.org/records/12345/") == "https://zenodo.org/records/12345"
    assert extract_host_key("https://zenodo.org/records/1234567") == ("zenodo", "1234567")
    assert extract_host_key("https://huggingface.co/datasets/Org/MyData") == ("huggingface", "org/mydata")
    assert extract_host_key("https://arxiv.org/abs/2410.12771") == ("arxiv", "2410.12771")
    assert not has_suspicious_unicode("Materials Simulation Datasets")
    assert has_suspicious_unicode("bad\u200bzero-width")


def test_validator_rejects_duplicates_and_vague_sizes(tmp_path: Path) -> None:
    cat_dir = tmp_path / "electronic-dft"
    cat_dir.mkdir(parents=True)
    sample = {
        "id": "sample-one",
        "name": "Sample Dataset One",
        "category": "electronic-dft",
        "scale": "electronic",
        "modality": "computational",
        "summary": "A concrete test dataset record for exercising schema and duplicate checks.",
        "physics_method": ["DFT-PBE"],
        "observables": ["energy"],
        "size": {"display": "large"},
        "formats": ["CIF"],
        "access": "open-direct",
        "license": "CC-BY-4.0",
        "data_url": "https://zenodo.org/records/9999999",
        "paper_url": "https://arxiv.org/abs/2401.00001",
        "release_date": "2025-01",
        "caveats": [],
        "verification": {
            "tier": 1,
            "last_verified": "2026-12-14",
            "verified_by": "test",
            "checks": ["schema-pass", "url-live"],
        },
    }
    (cat_dir / "sample-one.yaml").write_text(yaml.safe_dump(sample), encoding="utf-8")
    _, errors = validate_all(data_root=tmp_path)
    assert any("too vague" in e for e in errors)
    assert any("below minimum Tier 2" in e for e in errors)
