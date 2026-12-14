<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg" />
    <img src="assets/banner-light.svg" alt="awesome-matsim-datasets" width="100%" />
  </picture>
</p>

<p align="center">
  <a href="https://heshamfs.github.io/awesome-matsim-datasets/">Interactive Explorer</a> &middot;
  <a href="catalog/datasets.json">JSON Catalog</a> &middot;
  <a href="catalog/datasets.csv">CSV Export</a> &middot;
  <a href="catalog/llms.txt">llms.txt</a> &middot;
  <a href="SKILL.md">Agent Skill</a> &middot;
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

A continuously verified, machine-readable catalog of **22 multiscale datasets** for computational materials science and simulation, spanning electronic structure (DFT) and MLIP corpora through phase-field, continuum FEM, multiphysics, and experimental validation benchmarks.

Unlike static hand-edited Markdown tables, every entry lives in its own schema-validated YAML file under `data/datasets/`, passes automated host-API and paper cross-checks before merge, and builds this `README.md`, `catalog/datasets.json`, `catalog/datasets.csv`, `catalog/llms.txt`, and the interactive GitHub Pages explorer automatically.

## At a Glance

| Metric | Count |
|---|---:|
| Verified datasets | **22** |
| Physics scales / sections | **9** |
| Direct open download (no login) | **21** |
| Tier 3 (sample download & parse verified) | **0** |
| Tier 2 (live host API + paper cross-verified) | **22** |

<p align="center">
  <img src="assets/coverage.svg" alt="Verified dataset coverage by simulation scale" width="100%" />
</p>

## Verification Standard

Every entry placed on `main` passes a multi-stage verification pipeline:

1. **Pass 1 (Schema, Deduplication & Hygiene):** Validated against [`schema/dataset.schema.json`](schema/dataset.schema.json) via `scripts/validate.py` (no blank formats/sizes/licenses, no duplicate URLs/DOIs/record IDs, HTTPS-only, no URL shorteners).
2. **Pass 2 (Live Host API & Provenance Check):** Verified live via `scripts/verify_sources.py` against Zenodo, Figshare, Hugging Face Hub, GitHub, Crossref/DOI, DataCite, and arXiv APIs.
3. **Pass 3 (Independent Scientific Cross-Check):** Methods, observables, license terms, and caveats (such as MLIP-relaxed vs. DFT or non-commercial restrictions) are checked directly against the primary paper and data manifest.

**Verification tiers:** `T2` = Pass 1 + Pass 2 + independent paper/manifest audit (minimum bar for `main`). `T3` = `T2` plus sample file download/parse verification with a Python loader snippet.

## Contents

- [1. Electronic Structure & DFT](#1-electronic-structure-dft) (3)
- [2. MLIP Training Corpora & Atomistic Benchmarks](#2-mlip-training-corpora-atomistic-benchmarks) (3)
- [3. Molecular Dynamics, Polymers & Soft Matter](#3-molecular-dynamics-polymers-soft-matter) (2)
- [4. Microstructure, Phase-Field & Crystal Plasticity](#4-microstructure-phase-field-crystal-plasticity) (2)
- [5. Continuum Mechanics, FEM, Constitutive Models & Fracture](#5-continuum-mechanics-fem-constitutive-models-fracture) (2)
- [6. Multiphysics, CFD, Heat/Mass Transfer & Process Simulation](#6-multiphysics-cfd-heatmass-transfer-process-simulation) (3)
- [7. Experimental Validation & Characterization Benchmarks](#7-experimental-validation-characterization-benchmarks) (2)
- [8. Programmatic APIs, Federation Standards & Live Databases](#8-programmatic-apis-federation-standards-live-databases) (3)
- [9. AI Agents, Scientific LLM & Multimodal Simulation Benchmarks](#9-ai-agents-scientific-llm-multimodal-simulation-benchmarks) (2)
- [Use Programmatically or with AI Agents](#use-programmatically-or-with-ai-agents)
- [Contributing](#contributing)
- [Citation & License](#citation--license)

## 1. Electronic Structure & DFT

Bulk crystals, surfaces, defects, 2D materials, phonons, band structures, and catalysis computed from first principles.

| Dataset | Method | Observables | Size | Formats | Access & License | Links | Tier |
|---|---|---|---|---|---|---|---|
| **[Alexandria DFT Database](https://alexandria.icams.rub.de/)**<br>Large-scale open DFT database of 3D, 2D, and 1D inorganic crystals calculated with PBE, PBEsol, and SCAN functionals, widely used for crystal stability screening and MLIP pretraining. *Note: Full relaxation trajectories are distributed as sAlex rather than in the static summary files.* | DFT-PBE, DFT-PBEsol, DFT-SCAN | energy, forces, stress, band-gap | 5M+ relaxed crystals (PBE / PBEsol / SCAN) | JSON, Web-API | Open (direct) (`CC-BY-4.0`) | [Data](https://alexandria.icams.rub.de/) / [Paper](https://doi.org/10.1002/adma.202210788) | `T2` |
| **[JARVIS-DFT](https://github.com/usnistgov/jarvis)**<br>NIST high-throughput DFT database of 3D and 2D inorganic materials with OptB88vdW and TBmBJ band gaps, elastic tensors, phonons, dielectric, and exfoliation properties. | DFT-OptB88vdW, DFT-TBmBJ, DFPT | energy, band-gap, elastic-tensor, phonons | 75,993 3D + 1,103 2D materials | JSON, POSCAR, Web-API | Open (direct) (`NIST-PD`) | [Data](https://github.com/usnistgov/jarvis) / [Paper](https://doi.org/10.1038/s41524-020-00440-1) / [Code](https://github.com/usnistgov/jarvis) | `T2` |
| **[Materials Cloud 3D Crystals Database (MC3D)](https://mc3d.materialscloud.org/)**<br>Curated AiiDA-managed database of relaxed 3D inorganic crystal structures computed with Quantum ESPRESSO using SSSP efficiency/precision pseudopotentials and full provenance graphs. | DFT-PBEsol, Quantum-ESPRESSO | energy, forces, stress, crystal-structure | 35,000+ unique 3D crystals | CIF, JSON, Web-API | Open (direct) (`CC-BY-4.0`) | [Data](https://mc3d.materialscloud.org/) / [Paper](https://doi.org/10.1038/s41597-020-00637-5) | `T2` |

## 2. MLIP Training Corpora & Atomistic Benchmarks

Energy, force, and virial stress datasets and benchmarks for training and testing machine-learning interatomic potentials.

| Dataset | Method | Observables | Size | Formats | Access & License | Links | Tier |
|---|---|---|---|---|---|---|---|
| **[MatPES (Materials Potential Energy Surface)](https://matpes.ai/)**<br>Foundational potential energy surface dataset sampled via D-optimality across diverse inorganic chemistries with consistent PBE and r2SCAN energies, forces, and stresses. | DFT-PBE, DFT-r2SCAN, VASP | energy, forces, stress | 434,712 PBE + 387,897 r2SCAN structures | JSON, EXTXYZ | Open (direct) (`BSD-3-Clause`) | [Data](https://matpes.ai/) / [Paper](https://arxiv.org/abs/2503.04070) / [Code](https://github.com/materialsvirtuallab/matpes) | `T2` |
| **[MPtrj (Materials Project Trajectories)](https://figshare.com/articles/dataset/Materials_Project_Trjectory_MPtrj_Dataset/23713842)**<br>Complete DFT relaxation trajectories extracted from Materials Project (VASP PBE/PBE+U) with energies, forces, stresses, and magnetic moments; canonical training corpus for universal MLIPs. *Note: Mixes PBE and PBE+U settings following Materials Project compatibility corrections.* | DFT-PBE, DFT-PBE+U, VASP | energy, forces, stress, magnetic-moments | 1.58M frames / 145,923 crystals | JSON | Open (direct) (`CC-BY-4.0`) | [Data](https://figshare.com/articles/dataset/Materials_Project_Trjectory_MPtrj_Dataset/23713842) / [Paper](https://doi.org/10.1038/s42256-023-00716-3) / [Code](https://github.com/CederGroupHub/chgnet) | `T2` |
| **[OMat24 (Open Materials 2024)](https://huggingface.co/datasets/fairchem/OMAT24)**<br>Large-scale inorganic materials DFT dataset from Meta FAIR Chemistry containing rattled, AIMD, and relaxation structures across compositional and non-equilibrium space for training universal MLIPs. *Note: Uses VASP 54 PBE pseudopotentials (differs slightly from older MP VASP 52 settings).* | DFT-PBE, DFT-PBE+U, AIMD, VASP | energy, forces, stress | 110M+ DFT single-point calculations | ASE-DB, LMDB | Open (direct) (`CC-BY-4.0`) | [Data](https://huggingface.co/datasets/fairchem/OMAT24) / [Paper](https://arxiv.org/abs/2410.12771) / [Code](https://github.com/FAIR-Chem/fairchem) | `T2` |

## 3. Molecular Dynamics, Polymers & Soft Matter

Atomistic and coarse-grained trajectories, transport and thermal properties, polymers, electrolytes, and force-field benchmarks.

| Dataset | Method | Observables | Size | Formats | Access & License | Links | Tier |
|---|---|---|---|---|---|---|---|
| **[RadonPy Polymer Properties Dataset](https://github.com/RadonPy/RadonPy)**<br>All-atom classical molecular dynamics dataset of amorphous homopolymers calculated with LAMMPS/GAFF2 covering thermal conductivity, density, heat capacity, and refractive index. | MD-LAMMPS, GAFF2 | thermal-conductivity, density, heat-capacity, refractive-index | 1,077 amorphous homopolymers | CSV, LAMMPS | Open (direct) (`BSD-3-Clause`) | [Data](https://github.com/RadonPy/RadonPy) / [Paper](https://doi.org/10.1038/s41524-022-00906-4) / [Code](https://github.com/RadonPy/RadonPy) | `T2` |
| **[SPICE v2](https://zenodo.org/records/10975225)**<br>Quantum-mechanical reference dataset of drug-like small molecules, peptides, solvated systems, and ion pairs at omegaB97M-D3(BJ)/def2-TZVPPD for training biomolecular and soft-matter MLIPs. | DFT-wB97M-D3BJ | energy, forces, dipole, quadrupole | 2.0M+ conformations | HDF5 | Open (direct) (`CC0-1.0`) | [Data](https://zenodo.org/records/10975225) / [Paper](https://doi.org/10.1038/s41597-022-01882-6) / [Code](https://github.com/openmm/spice-dataset) | `T2` |

## 4. Microstructure, Phase-Field & Crystal Plasticity

Grain growth, solidification, spinodal decomposition, phase-field benchmarks, EBSD, and 3D microstructure volumes.

| Dataset | Method | Observables | Size | Formats | Access & License | Links | Tier |
|---|---|---|---|---|---|---|---|
| **[Mechanical MNIST Cahn-Hilliard](https://github.com/elejeune11/Mechanical-MNIST-Cahn-Hilliard)**<br>Coupled Cahn-Hilliard phase-separation microstructure trajectories paired with finite-element large-deformation mechanical responses for training microstructure-to-property surrogates. *Note: Bulk data archives are hosted on OpenBU and linked from the repository README.* | Phase-Field, Cahn-Hilliard, FEM-FEniCS | microstructure-2d, strain-energy, displacement-field, reaction-force | 104,813 phase-field microstructures | CSV, NPY-NPZ, PNG-TIFF | Open (direct) (`MIT`) | [Data](https://github.com/elejeune11/Mechanical-MNIST-Cahn-Hilliard) / [Paper](https://doi.org/10.1016/j.commatsci.2021.110668) / [Code](https://github.com/elejeune11/Mechanical-MNIST-Cahn-Hilliard) | `T2` |
| **[NIST PFHub Phase-Field Benchmarks](https://pages.nist.gov/pfhub/)**<br>Community-verified benchmark problem definitions and reference simulation outputs for Cahn-Hilliard spinodal decomposition, Ostwald ripening, dendritic solidification, and grain growth. | Phase-Field, Cahn-Hilliard, Allen-Cahn | free-energy, phase-fraction, interface-velocity, microstructure-2d | 8 benchmark suites / 60+ solver submissions | CSV, JSON, Other | Open (direct) (`NIST-PD`) | [Data](https://pages.nist.gov/pfhub/) / [Paper](https://doi.org/10.1016/j.commatsci.2016.09.022) / [Code](https://github.com/usnistgov/pfhub) | `T2` |

## 5. Continuum Mechanics, FEM, Constitutive Models & Fracture

Stress-strain histories, elastoplasticity, hyperelasticity, RVE homogenization, fracture, and composite mechanics.

| Dataset | Method | Observables | Size | Formats | Access & License | Links | Tier |
|---|---|---|---|---|---|---|---|
| **[FEM-bench](https://github.com/elejeune11/FEM-bench)**<br>Benchmark suite of heterogeneous continuum-mechanics finite-element problems designed for evaluating neural operators and surrogate models under out-of-distribution geometry and loading shifts. *Note: Check repository releases for exact dataset archive sizes per sub-benchmark.* | FEM, Continuum-Mechanics | displacement-field, stress-field, strain-energy | Multiple heterogeneous FEM suites (see repo) | NPY-NPZ, CSV, Other | Open (direct) (`MIT`) | [Data](https://github.com/elejeune11/FEM-bench) / [Code](https://github.com/elejeune11/FEM-bench) | `T2` |
| **[Mechanical MNIST](https://github.com/elejeune11/Mechanical-MNIST)**<br>Benchmark finite-element dataset of heterogeneous Neo-Hookean materials subjected to uniaxial, equibiaxial, shear, and confined-compression loading with full-field displacements and strain energy. *Note: Raw archives are distributed via OpenBU links documented in the repository.* | FEM-FEniCS, Hyperelasticity | displacement-field, strain-energy, reaction-force, stiffness-map | 70,000 heterogeneous FEM samples | CSV, PNG-TIFF | Open (direct) (`MIT`) | [Data](https://github.com/elejeune11/Mechanical-MNIST) / [Paper](https://doi.org/10.1016/j.eml.2020.100659) / [Code](https://github.com/elejeune11/Mechanical-MNIST) | `T2` |

## 6. Multiphysics, CFD, Heat/Mass Transfer & Process Simulation

PDE surrogate benchmarks, coupled thermal-fluid simulations, and manufacturing process datasets.

| Dataset | Method | Observables | Size | Formats | Access & License | Links | Tier |
|---|---|---|---|---|---|---|---|
| **[AirfRANS](https://github.com/Extrality/AirfRANS)**<br>High-Reynolds-number 2D incompressible RANS CFD simulations around NACA airfoils solved with OpenFOAM on unstructured meshes for testing mesh-based GNN and operator surrogates. | CFD-RANS, OpenFOAM | velocity, pressure, turbulent-viscosity, lift-drag | 1,000 RANS simulations (~180k cells each) | VTK-VTU | Open (direct) (`ODbL-1.0`) | [Data](https://github.com/Extrality/AirfRANS) / [Paper](https://arxiv.org/abs/2212.07564) / [Code](https://github.com/Extrality/AirfRANS) | `T2` |
| **[PDEBench](https://github.com/pdebench/PDEBench)**<br>Standardized scientific ML benchmark covering 11 time-dependent and steady PDEs including compressible/incompressible Navier-Stokes, diffusion-reaction, Burgers, and Darcy flow. *Note: Data files are hosted on DaRUS and downloaded through the repository's download script.* | Finite-Volume, Finite-Difference, CFD | pde-fields, velocity, density, pressure | 11 PDE benchmark suites (~10k+ trajectories) | HDF5 | Open (direct) (`MIT`) | [Data](https://github.com/pdebench/PDEBench) / [Paper](https://arxiv.org/abs/2210.07182) / [Code](https://github.com/pdebench/PDEBench) | `T2` |
| **[The Well](https://github.com/PolymathicAI/the_well)**<br>Large-scale standardized collection of 16 multiphysics PDE simulation datasets spanning Rayleigh-Benard convection, turbulent radiative layers, viscoelastic fluids, acoustic scattering, and MHD. *Note: Full corpus is 15 TB; individual physics subsets can be downloaded separately via the CLI.* | Spectral-DNS, Finite-Volume, Multiphysics-PDE | pde-fields, velocity, temperature, pressure | 15 TB across 16 physics datasets | HDF5 | Open (direct) (`CC-BY-4.0`) | [Data](https://github.com/PolymathicAI/the_well) / [Paper](https://arxiv.org/abs/2412.00568) / [Code](https://github.com/PolymathicAI/the_well) | `T2` |

## 7. Experimental Validation & Characterization Benchmarks

Diffraction, microscopy, spectroscopy, thermochemistry, and mechanical testing benchmarks for validating simulations.

| Dataset | Method | Observables | Size | Formats | Access & License | Links | Tier |
|---|---|---|---|---|---|---|---|
| **[Crystallography Open Database (COD)](https://www.crystallography.net/cod/)**<br>Open-access experimental crystal structure archive of inorganic, metal-organic, organometallic, and organic compounds in standardized CIF format for validating simulated crystal structures. *Note: Excludes biopolymers; structures can contain partial occupancies or disorder requiring preprocessing for DFT.* | XRD, Neutron-Diffraction | crystal-structure, lattice-parameters, space-group | 520,000+ experimental CIF structures | CIF, SQLite, Web-API | Open (direct) (`CC0-1.0`) | [Data](https://www.crystallography.net/cod/) / [Paper](https://doi.org/10.1093/nar/gkr900) | `T2` |
| **[NIST TRC ThermoML Archive](https://trc.nist.gov/ThermoML.html)**<br>IUPAC-standardized XML archive of critically evaluated experimental thermophysical and thermochemical property measurements (densities, enthalpies, phase equilibria, transport) for force-field validation. | Calorimetry, Phase-Equilibria, Thermophysics | density, enthalpy, heat-capacity, viscosity | Journal-wide curated archive (100k+ XML files) | XML | Open (direct) (`NIST-PD`) | [Data](https://trc.nist.gov/ThermoML.html) / [Paper](https://doi.org/10.1021/ci050469j) | `T2` |

## 8. Programmatic APIs, Federation Standards & Live Databases

Query APIs, federated standards (OPTIMADE), and continuously updated simulation platforms.

| Dataset | Method | Observables | Size | Formats | Access & License | Links | Tier |
|---|---|---|---|---|---|---|---|
| **[Materials Project API](https://github.com/materialsproject/api)**<br>Programmatic REST and Python client (`mp-api`) for Materials Project covering 154k+ inorganic crystals, electronic band structures, elastic tensors, piezoelectricity, surfaces, and battery intercalation data. *Note: Requires a free Materials Project account and API key for programmatic queries.* | DFT-PBE, DFT-r2SCAN, VASP | energy, band-gap, elastic-tensor, phonons | 154,000+ inorganic materials (live database) | Web-API, JSON, CIF | Open (registration) (`CC-BY-4.0`) | [Data](https://github.com/materialsproject/api) / [Paper](https://doi.org/10.1063/1.4812323) / [Code](https://github.com/materialsproject/api) | `T2` |
| **[NOMAD Repository & Archive](https://about.nomad-lab.eu/)**<br>FAIRmat open repository and normalized schema archive hosting raw input/output files from 60+ atomistic and electronic-structure simulation codes (VASP, QE, FHI-aims, CP2K, LAMMPS) plus experimental ELN records. | DFT, MD, Electronic-Structure, FAIR-Archive | energy, forces, band-structure, dos | 19M+ parsed entries (live archive) | Web-API, JSON, HDF5, Other | Open (direct) (`CC-BY-4.0`) | [Data](https://about.nomad-lab.eu/) / [Paper](https://doi.org/10.21105/joss.05388) / [Code](https://github.com/nomad-coe/nomad) | `T2` |
| **[OPTIMADE Federated Materials API](https://www.optimade.org/)**<br>Open REST API specification and live provider registry unifying queries across 20+ major materials databases (Materials Project, NOMAD, Materials Cloud, AFLOW, OQMD, COD, Alexandria, JARVIS). *Note: Individual upstream providers apply their own data licenses and rate limits.* | Federated-API, DFT, Experimental | crystal-structure, composition, lattice-parameters | 20+ federated providers / 10M+ structures | Web-API, JSON | Open (direct) (`MIT`) | [Data](https://www.optimade.org/) / [Paper](https://doi.org/10.1038/s41597-021-00974-z) / [Code](https://github.com/Materials-Consortia/OPTIMADE) | `T2` |

## 9. AI Agents, Scientific LLM & Multimodal Simulation Benchmarks

Evaluations and datasets for scientific reasoning, tool use, and simulation workflows.

| Dataset | Method | Observables | Size | Formats | Access & License | Links | Tier |
|---|---|---|---|---|---|---|---|
| **[ChemBench](https://huggingface.co/datasets/jablonkagroup/ChemBench)**<br>Automated evaluation benchmark of 2,700+ curated question-answer tasks across chemistry, materials science, spectroscopy, and computational modeling designed to evaluate LLMs and scientific agents. | LLM-Evaluation, Chemistry, Materials-Science | reasoning-accuracy, calibration, domain-qa | 2,788 curated QA tasks | JSON, Parquet | Open (direct) (`MIT`) | [Data](https://huggingface.co/datasets/jablonkagroup/ChemBench) / [Paper](https://arxiv.org/abs/2404.01475) / [Code](https://github.com/lamalab-org/chembench) | `T2` |
| **[Matbench Discovery](https://github.com/janosh/matbench-discovery)**<br>Standardized evaluation framework and WBM test benchmark assessing universal MLIPs on high-throughput crystal stability discovery, geometry relaxation, and phonon thermal conductivity. | MLIP-Benchmark, DFT-PBE, Phonons | energy-above-hull, forces, thermal-conductivity, crystal-structure | 256,963 WBM test structures + phonon suite | JSON, CSV, EXTXYZ | Open (direct) (`MIT`) | [Data](https://github.com/janosh/matbench-discovery) / [Paper](https://doi.org/10.1038/s42256-025-01055-1) / [Code](https://github.com/janosh/matbench-discovery) | `T2` |

## Use Programmatically or with AI Agents

- **Interactive Explorer:** Browse and filter by scale, physics method, observables, format, license, and open-direct access at https://heshamfs.github.io/awesome-matsim-datasets/.
- **Python / DuckDB:** Download [`catalog/datasets.json`](catalog/datasets.json) or [`catalog/datasets.csv`](catalog/datasets.csv) directly.
- **AI Coding Agents:** Load [`SKILL.md`](SKILL.md) (works with Claude Code, Codex, Antigravity, Cursor, and Gemini CLI) or point your agent to [`catalog/llms.txt`](catalog/llms.txt). Pairs directly with [`HeshamFS/materials-simulation-skills`](https://github.com/HeshamFS/materials-simulation-skills).

```bash
# Validate schema, deduplication, and hygiene locally
python scripts/validate.py

# Run live URL + host API provenance verification
python scripts/verify_sources.py

# Rebuild README, JSON/CSV/llms.txt exports, and coverage.svg
python scripts/build_catalog.py
```

## Contributing

Contributions are welcome and merge-conflict free. Each dataset lives in its own file under `data/datasets/<category>/<slug>.yaml`. See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the schema fields, verification checklist, and PR workflow, or open a dataset suggestion via the [Suggest a Dataset](https://github.com/HeshamFS/awesome-matsim-datasets/issues/new?template=suggest-dataset.yml) issue form.

## Citation & License

- **Code, schemas, and explorer:** Apache-2.0 ([`LICENSE`](LICENSE)).
- **Curated dataset metadata and catalog exports:** CC-BY-4.0 ([`LICENSE-DATA`](LICENSE-DATA)).
- **Upstream datasets:** Each listed dataset retains its own declared license.

```bibtex
@misc{salama2026awesomematsimdatasets,
  author       = {Hesham Salama},
  title        = {awesome-matsim-datasets: Verified Multiscale Datasets for Materials Simulation},
  year         = {2026},
  publisher    = {GitHub},
  url          = {https://github.com/HeshamFS/awesome-matsim-datasets}
}
```
