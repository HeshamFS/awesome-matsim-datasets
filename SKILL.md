---
name: matsim-dataset-finder
description: Find verified multiscale materials simulation datasets across DFT, MLIPs, molecular dynamics, phase-field, continuum FEM, multiphysics, and experimental validation benchmarks from catalog/datasets.json with checked URLs, formats, and licenses.
compatibility: Works with any agent that can read local JSON/YAML files or run Python 3.10+.
metadata:
  author: Hesham Salama
  version: "0.1.0"
---

# Materials Simulation Dataset Finder

Use this skill when a user asks for datasets for computational materials science, DFT, machine-learning interatomic potentials (MLIPs), molecular dynamics, phase-field, microstructure, finite-element / continuum mechanics, multiphysics CFD, or experimental validation benchmarks.

## Workflow

1. Read `catalog/datasets.json` (or `catalog/llms-full.txt` for a quick scan) instead of guessing dataset URLs, sizes, formats, or licenses from memory.
2. Filter strictly by the user's constraints:
   - `scale` (`electronic`, `atomistic`, `mesoscale`, `continuum`, `multiscale`, `experimental`, `platform`)
   - `physics_method` (e.g., `DFT-PBE`, `DFT-r2SCAN`, `MD-LAMMPS`, `Phase-Field`, `FEM`, `4D-STEM`)
   - `observables` (e.g., `energy`, `forces`, `stress`, `phonons`, `stress-strain`, `microstructure-3d`, `pde-fields`)
   - `formats` (`EXTXYZ`, `HDF5`, `Parquet`, `CIF`, `VTK-VTU`, `ASE-DB`, `CSV`, etc.)
   - `access` (`open-direct` if the user needs unauthenticated bulk download) and `license` (check for `CC-BY-NC` or `non-commercial` restrictions before recommending for commercial use)
   - `verification.tier` (prefer Tier 3 sample-parsed or Tier 2 paper+API verified entries)
3. Always report:
   - Dataset name, direct `data_url`, `paper_url`, `size.display`, `formats`, `license`, and `verification.tier`.
   - Every item in `caveats` (for example: MLIP-relaxed structures rather than DFT, gated Hugging Face access, or non-commercial licenses).
   - The `loader_snippet` when present.
4. Never fabricate URLs, DOIs, sizes, or license terms that are not present in `catalog/datasets.json`.
