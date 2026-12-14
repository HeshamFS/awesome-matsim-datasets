# Contributing to awesome-matsim-datasets

Contributions are welcome across all nine multiscale materials simulation categories. Because each dataset lives in its own YAML file under `data/datasets/<category>/<slug>.yaml`, pull requests do not conflict with each other on `README.md`.

## Acceptance Bar

Every dataset placed on `main` must meet these standards:

1. **Directly useful for materials simulation or validation:** electronic structure/DFT, MLIPs, MD/polymers, phase-field/microstructure, continuum FEM/constitutive mechanics, multiphysics/CFD, experimental validation benchmarks, live APIs/standards, or scientific simulation agent benchmarks.
2. **Concrete metadata (no guesswork):** specify real counts with units (or `Not stated` if genuinely unpublished), real file formats, real SPDX license (or `Not-Stated`), and explicit `caveats` (non-commercial terms, login/API-key requirements, synthetic/MLIP-relaxed structures, or public-subset-only releases).
3. **Pass 1 + Pass 2 + Pass 3 verified (Tier 2 minimum):**
   - Pass 1: `python scripts/validate.py` passes with zero errors (schema, deduplication, HTTPS hygiene).
   - Pass 2: `python scripts/verify_sources.py --id <slug>` passes live URL and host API checks (Zenodo, Figshare, Hugging Face, GitHub, Crossref/DOI, arXiv).
   - Pass 3: An independent cross-check confirms methods, observables, license, and size against the primary paper and data host.

## How to Add a Dataset

1. Fork the repository and create a branch (`add-<slug>`).
2. Add one YAML file at `data/datasets/<category>/<slug>.yaml` matching `schema/dataset.schema.json`.
3. Run the local verification and catalog builder:

```bash
python scripts/validate.py
python scripts/verify_sources.py --id <slug>
python scripts/build_catalog.py
pytest
```

4. Commit both your YAML file and the regenerated catalog files (`README.md`, `assets/coverage.svg`, `catalog/*`, `site/data/datasets.json`), then open a pull request.

## Suggesting a Dataset Without a PR

Use the [Suggest a Dataset](https://github.com/HeshamFS/awesome-matsim-datasets/issues/new?template=suggest-dataset.yml) issue form with the data URL and primary paper DOI/arXiv link.
