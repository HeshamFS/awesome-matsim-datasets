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

A continuously verified, machine-readable catalog of **187 multiscale datasets** for computational materials science and simulation, spanning electronic structure (DFT) and MLIP corpora through phase-field, continuum FEM, multiphysics, and experimental validation benchmarks.

Unlike static hand-edited Markdown tables, every entry lives in its own schema-validated YAML file under `data/datasets/`, passes automated host-API and paper cross-checks before merge, and builds this `README.md`, `catalog/datasets.json`, `catalog/datasets.csv`, `catalog/llms.txt`, and the interactive GitHub Pages explorer automatically.

## Domain Directory

All **187 verified datasets** (167 open direct download, 187 Tier 2, 0 Tier 3) across **9 simulation domains**. For live search, faceted filtering, side-by-side comparison, and one-click BibTeX, open the **[Interactive Explorer](https://heshamfs.github.io/awesome-matsim-datasets/)**.

| Domain | Count | Representative Datasets |
|---|---:|---|
| [1. Electronic Structure & DFT](#1-electronic-structure-dft) | **9** | Alexandria DFT Database, Halo8, JARVIS-DFT |
| [2. MLIP Training Corpora & Atomistic Benchmarks](#2-mlip-training-corpora-atomistic-benchmarks) | **32** | Alex-MP-20 (MatterGen), AM26 (Amorphous Materials), ANI-2x |
| [3. Molecular Dynamics, Polymers & Soft Matter](#3-molecular-dynamics-polymers-soft-matter) | **11** | AdsZeo, GEOM, MISATO |
| [4. Microstructure, Phase-Field & Crystal Plasticity](#4-microstructure-phase-field-crystal-plasticity) | **11** | Inconel 718 3D Microstructure + Deformation, LiFePO4 Phase-Field Benchmark (DTU), Material Fracturing & Failure (LANL) |
| [5. Continuum Mechanics, FEM, Constitutive Models & Fracture](#5-continuum-mechanics-fem-constitutive-models-fracture) | **5** | CrackMNIST, FEM-bench, Luminary SHIFT datasets |
| [6. Multiphysics, CFD, Heat/Mass Transfer & Process Simulation](#6-multiphysics-cfd-heatmass-transfer-process-simulation) | **15** | AirfRANS, APEBench, BubbleML 2.0 |
| [7. Experimental Validation & Characterization Benchmarks](#7-experimental-validation-characterization-benchmarks) | **46** | 3DSC, 4D-STEM Diffraction Benchmark, AqSolDB |
| [8. Programmatic APIs, Federation Standards & Live Databases](#8-programmatic-apis-federation-standards-live-databases) | **21** | Atompack (LeMaterial), CAS Common Chemistry, Chemotion Repository |
| [9. AI Agents, Scientific LLM & Multimodal Simulation Benchmarks](#9-ai-agents-scientific-llm-multimodal-simulation-benchmarks) | **37** | AtomWorld, AutoMat, ChEBI-20 |

<p align="center">
  <img src="assets/coverage.svg" alt="Verified dataset coverage by simulation domain" width="100%" />
</p>

## Verification Standard

Every entry placed on `main` passes a multi-stage verification pipeline:

1. **Pass 1 (Schema, Deduplication & Hygiene):** Validated against [`schema/dataset.schema.json`](schema/dataset.schema.json) via `scripts/validate.py` (no blank formats/sizes/licenses, no duplicate URLs/DOIs/record IDs, HTTPS-only, no URL shorteners).
2. **Pass 2 (Live Host API & Provenance Check):** Verified live via `scripts/verify_sources.py` against Zenodo, Figshare, Hugging Face Hub, GitHub, Crossref/DOI, DataCite, and arXiv APIs.
3. **Pass 3 (Independent Scientific Cross-Check):** Methods, observables, license terms, and caveats (such as MLIP-relaxed vs. DFT or non-commercial restrictions) are checked directly against the primary paper and data manifest.

**Verification tiers:** `T2` = Pass 1 + Pass 2 + independent paper/manifest audit (minimum bar for `main`). `T3` = `T2` plus sample file download/parse verification with a Python loader snippet.

## 1. Electronic Structure & DFT

Bulk crystals, surfaces, defects, 2D materials, phonons, band structures, and catalysis computed from first principles.

<details>
<summary><strong>Browse 9 verified datasets in Electronic Structure & DFT</strong></summary>

- **[Alexandria DFT Database](https://alexandria.icams.rub.de/)** `DFT-PBE, DFT-PBEsol, DFT-SCAN` `5M+ relaxed crystals (PBE / PBEsol / SCAN)` `JSON, Web-API` `Open (direct) / CC-BY-4.0` `T2` &middot; [Data](https://alexandria.icams.rub.de/) &middot; [Paper](https://doi.org/10.1002/adma.202210788)
  <br>Large-scale open DFT database of 3D, 2D, and 1D inorganic crystals calculated with PBE, PBEsol, and SCAN functionals, widely used for crystal stability screening and MLIP pretraining. *Caveat: Full relaxation trajectories are distributed as sAlex rather than in the static summary files.*
- **[Halo8](https://zenodo.org/records/16737590)** `CFD-RANS` `~20.1M structures / ~19k pathways` `SQLite` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/16737590)
  <br>Largest open reaction-pathway dataset with halogens, computed at ωB97X-3c, filling the halogen gap left by Transition1x-style CHNO sets (Scientific Data, Oct 2025; correction Jan 2026). Directly relevant to pharmaceutical and materials reactivity.
- **[JARVIS-DFT](https://github.com/usnistgov/jarvis)** `DFT-OptB88vdW, DFT-TBmBJ, DFPT` `75,993 3D + 1,103 2D materials` `JSON, POSCAR, Web-API` `Open (direct) / NIST-PD` `T2` &middot; [Data](https://github.com/usnistgov/jarvis) &middot; [Paper](https://doi.org/10.1038/s41524-020-00440-1)
  <br>NIST high-throughput DFT database of 3D and 2D inorganic materials with OptB88vdW and TBmBJ band gaps, elastic tensors, phonons, dielectric, and exfoliation properties.
- **[Materials Cloud 3D Crystals Database (MC3D)](https://mc3d.materialscloud.org/)** `DFT-PBEsol, Quantum-ESPRESSO` `35,000+ unique 3D crystals` `CIF, JSON, Web-API` `Open (direct) / CC-BY-4.0` `T2` &middot; [Data](https://mc3d.materialscloud.org/) &middot; [Paper](https://doi.org/10.1038/s41597-020-00637-5)
  <br>Curated AiiDA-managed database of relaxed 3D inorganic crystal structures computed with Quantum ESPRESSO using SSSP efficiency/precision pseudopotentials and full provenance graphs.
- **[Materials Cloud MC2D](https://mc2d.materialscloud.org/)** `DFT` `2,683 2D materials` `JSON` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://mc2d.materialscloud.org/)
  <br>2D candidates obtained by screening layered 3D compounds for exfoliability, with relaxed monolayers and electronic properties; the 2023 ACS Nano expansion is the current release. Second part of the Materials Cloud TODO.
- **[OE62](https://doi.org/10.14459/2019mp1507656)** `CFD-LES, SEM, Benchmark` `61,489 molecules` `EXTXYZ` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.14459/2019mp1507656)
  <br>Benchmark for orbital-energy and ionization-level prediction of realistic, larger organic molecules, including GW quasiparticle energies; widely used for organic semiconductor screening.
- **[RGD1](https://doi.org/10.6084/m9.figshare.21066901)** `DFT-B3LYP, CCSD(T), CFD-RANS` `176,992 reactions with TSs` `HDF5, CSV` `Public subset / Not-Stated` `T2` &middot; [Data](https://doi.org/10.6084/m9.figshare.21066901)
  <br>Largest open CHNO TS dataset from graph-enumerated reactions at B3LYP-D3/TZVP with a CCSD(T)-F12 subset; standard training/OOD set for barrier prediction and TS generation, and source of HORM's OOD split. *Caveat: Only a public subset is openly downloadable.*
- **[SQuIRL](https://doi.org/10.6084/m9.figshare.30734843)** `CFD-LES` `133,883 molecules` `HDF5` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.6084/m9.figshare.30734843)
  <br>Harmonic IR frequencies, intensities and force constants for all QM9 molecules at ωB97X-D/aug-cc-pVTZ, a much higher level than earlier QM9 spectral sets (Scientific Data, Apr 2026). Training data for spectrum prediction and spectrum-to-structure models.
- **[tmQMg*](https://zenodo.org/records/17209767)** `DFT, CFD-RANS` `74,281 TMCs × 30 excited states` `CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/17209767)
  <br>TD-DFT (ωB97xd/def2SVP) excitation energies, oscillator strengths, NTO charge-transfer character and solvatochromic shifts for TMCs from the CSD, the largest open excited-state set for inorganic complexes (JCIM, Oct 2025). Supports ML for.

</details>

## 2. MLIP Training Corpora & Atomistic Benchmarks

Energy, force, and virial stress datasets and benchmarks for training and testing machine-learning interatomic potentials.

<details>
<summary><strong>Browse 32 verified datasets in MLIP Training Corpora & Atomistic Benchmarks</strong></summary>

- **[Alex-MP-20 (MatterGen)](https://github.com/microsoft/mattergen/tree/main/data-release)** `DFT-PBE, CFD-LES` `~600k train + 846k reference structures` `CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/microsoft/mattergen/tree/main/data-release)
  <br>Union of MP-20 and Alexandria re-relaxed with consistent PBE settings, released with MatterGen and now the de facto large training set for crystal generative models (DiffCSP, OMatG, etc.); the reference set enables stability/novelty (SUN) scoring.
- **[AM26 (Amorphous Materials)](https://github.com/vldgroup/AM26)** `DFT, CFD-RANS, TEM` `5 amorphous systems` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/vldgroup/AM26)
  <br>Deringer group benchmark showing that current foundation MLIPs transfer poorly to disordered phases; provides melt-quench reference structures, DFT labels and leaderboard scripts. Fills a gap since most uMLIP benchmarks are crystalline.
- **[ANI-2x](https://zenodo.org/records/10108942)** `CFD-LES, Benchmark` `~4.6M conformers` `HDF5` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/10108942)
  <br>Active-learned off-equilibrium conformers extending ANI-1x to S, F and Cl; the 2023 Zenodo release adds relabelings at ωB97X/def2-TZVPP, ωB97M-D3BJ, ωB97M-V and B97-3c, making it a multi-fidelity benchmark. Repo lists ANI-1x/1ccx but not ANI-2x.
- **[AQVolt26](https://huggingface.co/collections/SandboxAQ/aqvolt26)** `DFT-r2SCAN, TEM` `322,656 r2SCAN single points (public subset gated)` `Parquet` `Open (registration) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/collections/SandboxAQ/aqvolt26)
  <br>SandboxAQ dataset of high-temperature, strongly distorted halide configurations that exposes energy errors of foundation MLIPs in soft ionic conductors; co-training fixes them. The public HF repo is gated and appears to expose only a subset split. *Caveat: Requires registration, login, or an API key to download or query.*
- **[DES370K / DES5M](https://zenodo.org/records/5676266)** `CCSD(T), Benchmark` `370k CCSD(T) + ~5M SNS-MP2 dimer geometries` `CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/5676266)
  <br>D. E. Shaw Research gold-standard interaction energies, the reference for training and benchmarking intermolecular terms of MLIPs and force fields. In the OpenQDC interaction collection; DES5M is at zenodo.org/records/5706002.
- **[ELEMENTA (Kairos Materials)](https://huggingface.co/datasets/kairosmaterial/ELEMENTA)** `DFT` `~39M public frames + 4.7M spin frames (full corpus ~210M)` `EXTXYZ` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/kairosmaterial/ELEMENTA)
  <br>Composition-complete DFT corpus built by random structure search over enumerated unary, binary and ternary formulas, so it is not tied to known prototypes; the public release covers all unary/binary chemistries plus small ternaries and the full.
- **[GNoME (DeepMind)](https://github.com/google-deepmind/materials_discovery)** `DFT-r2SCAN, DFT` `~381k new stable crystals (520k+ near hull)` `CSV, CIF` `Public subset / Not-Stated` `T2` &middot; [Data](https://github.com/google-deepmind/materials_discovery)
  <br>Google DeepMind's DFT-verified expansion of the convex hull, with summary energies, r2SCAN checks for binaries/ternaries and structures by composition; widely used as a reference hull and generative-model novelty set. Only the near-stable subset is. *Caveat: Only a public subset is openly downloadable.*
- **[HE26 (Heavy Elements)](https://doi.org/10.6084/m9.figshare.31429325)** `CFD-LES` `8 heavy/actinide elements (solids, oxides)` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.6084/m9.figshare.31429325)
  <br>First-principles data for elements absent from MPtrj/OMat24, used to extend MACE-Osaka26 to 97 elements; a small but unique coverage extension for universal potentials in nuclear applications.
- **[HORM (Hessians)](https://zenodo.org/records/17217897)** `CFD-RANS` `1.84M Hessians` `LMDB` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/17217897)
  <br>Largest open molecular Hessian dataset (ωB97x/6-31G(d)) sampled from Transition1x and RGD1 geometries, enabling Hessian-informed training of reactive MLIPs for TS search and vibrational analysis (Scientific Data, Dec 2025).
- **[LeMat-Rho](https://huggingface.co/datasets/LeMaterial/LeMat-Rho)** `DFT-r2SCAN` `69,117 r2SCAN charge densities` `Parquet` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/LeMaterial/LeMat-Rho)
  <br>LeMaterial r2SCAN recalculations of AFLOW/OQMD/MP structures with compressed CHGCAR/AECCAR densities, Bader charges, forces and stresses; one of very few open charge-density sets for electron-density and charge-aware ML (first posted Jun 2025, updated.
- **[MAD-1.6 (r2SCAN)](https://archive.materialscloud.org/records/ffd5a-1hc37)** `DFT-r2SCAN, DFT-PBEsol, DFT-PBE` `362,646 r2SCAN configs (102 elements)` `EXTXYZ` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://archive.materialscloud.org/records/ffd5a-1hc37)
  <br>Successor to the already-listed MAD (PBEsol, ~96k structures): recomputed with all-electron FHI-aims r2SCAN, extended to 102 elements, molecular clusters and adsorbed molecules, with uncertainty-based outlier removal (MAD-1.5 appeared Mar 2026). Best.
- **[MAG188](https://huggingface.co/datasets/kairosmaterial/MAG188)** `DFT-PBE, Benchmark` `188 materials / 14,642 spin-resolved frames` `EXTXYZ, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/kairosmaterial/MAG188)
  <br>Spin-polarized PBE(+U) relaxations of experimentally characterized magnets in their reported state plus up to 10 competing collinear orderings each, testing whether potentials resolve magnetic ground states; companion benchmark to ELEMENTA Spin.
- **[MatPES (Materials Potential Energy Surface)](https://matpes.ai/)** `DFT-PBE, DFT-r2SCAN, VASP` `434,712 PBE + 387,897 r2SCAN structures` `JSON, EXTXYZ` `Open (direct) / BSD-3-Clause` `T2` &middot; [Data](https://matpes.ai/) &middot; [Paper](https://arxiv.org/abs/2503.04070) &middot; [Code](https://github.com/materialsvirtuallab/matpes)
  <br>Foundational potential energy surface dataset sampled via D-optimality across diverse inorganic chemistries with consistent PBE and r2SCAN energies, forces, and stresses.
- **[MD17 / revised MD17 (rMD17)](https://doi.org/10.6084/m9.figshare.12672038)** `DFT-PBE, Molecular-Dynamics, CFD-LES` `10 molecules (100k frames each in rMD17)` `EXTXYZ, NPY-NPZ` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.6084/m9.figshare.12672038)
  <br>The most widely reported MLIP energy/force benchmark; rMD17 recomputes MD17 structures at tight-convergence PBE/def2-SVP to remove numerical noise. Original MD17 is hosted at sgdml.org; named in the quantum-machine.org TODO.
- **[MD22](https://www.sgdml.org/)** `DFT-PBE, CFD-LES, TEM` `7 systems (42 to 370 atoms)` `EXTXYZ, NPY-NPZ` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://www.sgdml.org/)
  <br>Large-system successor to MD17 (peptide, DHA, stachyose, DNA base pairs, buckyball catcher, double-walled nanotube) at PBE+MBD; standard test of MLIP accuracy and long-range interactions. Named in the quantum-machine.org TODO.
- **[MDR Phonon PBE (Alexandria)](https://alexandria.icams.rub.de/data/phonon_benchmark/)** `DFT-PBE, CFD-LES` `~10k PBE phonon calculations` `EXTXYZ` `Public subset / Not-Stated` `T2` &middot; [Data](https://alexandria.icams.rub.de/data/phonon_benchmark/)
  <br>PBE recalculation of the NIMS MDR phonon database used to show uMLIPs are 'ready for phonons'; a preprocessed 8,510-material Hessian subset for phonon fine-tuning (PFT, figshare 31049869) followed in Jan 2026. *Caveat: Only a public subset is openly downloadable.*
- **[MofasaDB (Orbital Materials)](https://huggingface.co/datasets/Orbital-Materials/MofasaDB)** `DFT` `200k+ generated MOFs` `ASE-DB, SQLite` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/Orbital-Materials/MofasaDB)
  <br>Orbital Materials' public release of structures from its Mofasa generative model with Zeo++, MOFid and MOFChecker descriptors; a large resource for MOF generative modeling and screening. Geometries are relaxed with the ORB MLIP rather than DFT.
- **[MP-20 / Perov-5 / Carbon-24 (CDVAE)](https://github.com/txie-93/cdvae/tree/main/data)** `Benchmark, LLM-Evaluation` `~45k / ~19k / ~10k structures` `CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/txie-93/cdvae/tree/main/data)
  <br>The three standard splits introduced with CDVAE that virtually every crystal generative or CSP model (DiffCSP, FlowMM, MatterGen, CrystaLLM) still reports on: varied chemistry (MP-20), fixed prototype with varied composition (Perov-5) and fixed.
- **[MPtrj (Materials Project Trajectories)](https://figshare.com/articles/dataset/Materials_Project_Trjectory_MPtrj_Dataset/23713842)** `DFT-PBE, DFT-PBE+U, VASP` `1.58M frames / 145,923 crystals` `JSON` `Open (direct) / CC-BY-4.0` `T2` &middot; [Data](https://figshare.com/articles/dataset/Materials_Project_Trjectory_MPtrj_Dataset/23713842) &middot; [Paper](https://doi.org/10.1038/s42256-023-00716-3) &middot; [Code](https://github.com/CederGroupHub/chgnet)
  <br>Complete DFT relaxation trajectories extracted from Materials Project (VASP PBE/PBE+U) with energies, forces, stresses, and magnetic moments; canonical training corpus for universal MLIPs. *Caveat: Mixes PBE and PBE+U settings following Materials Project compatibility corrections.*
- **[MPTS-52](https://figshare.com/articles/dataset/Materials_Project_Time_Split_Data/19991516)** `Benchmark` `MP compounds ≤52 sites, time-split` `JSON` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://figshare.com/articles/dataset/Materials_Project_Time_Split_Data/19991516)
  <br>Harder companion to MP-20 that splits by first-report date, so models must generate materials discovered after their training data; reported by DiffCSP, FlowMM and later CSP papers (now maintained in matbench-genmetrics).
- **[nablaDFT / ∇²DFT](https://github.com/AIRI-Institute/nablaDFT)** `DFT, CFD-LES` `1.94M molecules / 12.7M conformations` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/AIRI-Institute/nablaDFT)
  <br>ωB97X-D/def2-SVP energies, forces, Hamiltonian and overlap matrices plus relaxation trajectories for MOSES-derived drug-like molecules; one of the few large sets supporting Hamiltonian/wavefunction learning alongside conformational optimization.
- **[OC20NEB](https://github.com/facebookresearch/fairchem/blob/main/docs/catalysts/datasets/oc20neb.md)** `CFD-RANS, Benchmark` `932 NEB trajectories` `ASE-DB` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/facebookresearch/fairchem/blob/main/docs/catalysts/datasets/oc20neb.md)
  <br>Converged nudged-elastic-band trajectories on OC20 surfaces from the CatTSunami work; the main open benchmark for MLIP-accelerated transition-state searches in heterogeneous catalysis.
- **[OC22 (Open Catalyst 2022)](https://github.com/facebookresearch/fairchem/blob/main/docs/catalysts/datasets/oc22.md)** `DFT, TEM` `~62k oxide systems / 9.85M frames` `LMDB` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/facebookresearch/fairchem/blob/main/docs/catalysts/datasets/oc22.md)
  <br>Oxide-surface sequel to OC20 trained on DFT total energies rather than adsorption energies (S2EF-Total, IS2RE-Total, IS2RS tasks); a standard component of UMA, SevenNet-Omni and other multi-domain potentials. OC20 and OC25 are listed but OC22 is missing.
- **[ODAC25 (Open DAC 2025)](https://huggingface.co/facebook/ODAC25)** `DFT-PBE, DFT, CFD-LES` `~70M DFT single points / ~15k MOFs` `LMDB, ASE-DB` `Open (registration) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/facebook/ODAC25)
  <br>Successor to the listed ODAC23 with functionalized and synthetic frameworks, GCMC-derived high-energy placements and two extra adsorbates, labeled with PBE+D3; roughly doubles ODAC23 in size. HF download is gated (access request); ColabFit hosts mirrors. *Caveat: Requires registration, login, or an API key to download or query.*
- **[OMat24 (Open Materials 2024)](https://huggingface.co/datasets/fairchem/OMAT24)** `DFT-PBE, DFT-PBE+U, AIMD` `110M+ DFT single-point calculations` `ASE-DB, LMDB` `Open (direct) / CC-BY-4.0` `T2` &middot; [Data](https://huggingface.co/datasets/fairchem/OMAT24) &middot; [Paper](https://arxiv.org/abs/2410.12771) &middot; [Code](https://github.com/FAIR-Chem/fairchem)
  <br>Large-scale inorganic materials DFT dataset from Meta FAIR Chemistry containing rattled, AIMD, and relaxation structures across compositional and non-equilibrium space for training universal MLIPs. *Caveat: Uses VASP 54 PBE pseudopotentials (differs slightly from older MP VASP 52 settings).*
- **[QDπ Dataset](https://zenodo.org/records/14970869)** `CFD-LES` `1.6M structures; 13 elements` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/14970869)
  <br>Actively-learned, de-duplicated union of several sources relabeled consistently at ωB97M-D3(BJ)/def2-TZVPPD (SPICE level), designed as compact MLIP training data for drug-like and biomolecular simulation (Scientific Data, Apr 2025).
- **[QM7-X](https://zenodo.org/records/4288677)** `DFT-PBE, CFD-LES, Benchmark` `~4.2M structures, 42 properties` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/4288677)
  <br>Exhaustive sampling of GDB-13 isomers and their distorted geometries with 42 global and atomic properties at PBE0+MBD, a standard benchmark for multi-property and force learning. Named in the quantum-machine.org TODO.
- **[Reaction-QM](https://zenodo.org/records/18551029)** `DFT-B3LYP, CFD-RANS` `2.3M xTB + 200k B3LYP reactions / 23M IRC frames` `HDF5, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/18551029)
  <br>Million-scale reaction dataset that extends TS-level data beyond CHNO to second- and third-row elements, with full IRC trajectories for reactive MLIP training and barrier prediction (Scientific Data, Apr 2026). Complements Transition1x and RGD1 in.
- **[sAlex (train + val)](https://huggingface.co/datasets/facebook/OMAT24#salex-dataset)** `DFT, MLIP` `10.4M train + 553k val structures` `LMDB, ASE-DB` `Public subset / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/facebook/OMAT24#salex-dataset)
  <br>Meta FAIR's de-duplicated Alexandria trajectory subset with all WBM-matching prototypes removed and frames kept only when energies differ by >10 meV/atom; the standard companion to OMat24 and MPtrj for leaderboard-compliant uMLIP training. Requested. *Caveat: Only a public subset is openly downloadable.*
- **[uMOF](https://doi.org/10.6084/m9.figshare.33311829)** `DFT-r2SCAN, DFT, TEM` `85,524 r2SCAN-D4 configs / 19,950 MOFs` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.6084/m9.figshare.33311829)
  <br>Largest r2SCAN-D4 MOF DFT set to date (empty and gas-loaded frameworks, EOS, finite-temperature MD) from the Persson group, paired with an LLM-mined experimental benchmark and fine-tuned MACE models. Fills the gap beyond CoRE MOF/QMOF/ODAC23 at a.
- **[WBM Test Set](https://figshare.com/articles/dataset/22715158)** `DFT, Benchmark` `256,963 structures` `EXTXYZ, JSON, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://figshare.com/articles/dataset/22715158) &middot; [Code](https://github.com/janosh/matbench-discovery)
  <br>Five rounds of chemically guided element substitution on MP structures followed by MP-compatible DFT relaxation; it is the prospective test set behind Matbench Discovery and the reference against which training sets are de-duplicated. Requested in.
- **[WBM-MatPES](https://alexandria.icams.rub.de/data/matpes/wbm/)** `DFT-PBE, Benchmark` `182,427 test structures + 47,792 high-pressure (to 150 GPa)` `JSON, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://alexandria.icams.rub.de/data/matpes/wbm/)
  <br>Recomputes the WBM discovery test set with uniform MatPES PBE settings (no Hubbard U, no empirical corrections) so MatPES-trained potentials can be scored against a consistent reference; ships two hulls to expose false 'discoveries' and six pressure.

</details>

## 3. Molecular Dynamics, Polymers & Soft Matter

Atomistic and coarse-grained trajectories, transport and thermal properties, polymers, electrolytes, and force-field benchmarks.

<details>
<summary><strong>Browse 11 verified datasets in Molecular Dynamics, Polymers & Soft Matter</strong></summary>

- **[AdsZeo](https://zenodo.org/records/21445386)** `Molecular-Dynamics` `4,775 frameworks × 13 pressures (12.4M frames)` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/21445386)
  <br>Unlike isotherm-only screening sets, it stores the equilibrium molecule and cation coordinates behind each loading, enabling generative and density-estimation models of adsorbates in charged pores.
- **[GEOM](https://doi.org/10.7910/DVN/JNGTDF)** `DFT, CFD-LES, SEM` `~37M conformers / 450k+ molecules` `Other` `Public subset / Not-Stated` `T2` &middot; [Data](https://doi.org/10.7910/DVN/JNGTDF)
  <br>Energy-annotated CREST/GFN2-xTB conformer ensembles with Boltzmann weights (DFT for a BACE subset); the default training and evaluation set for 3D conformer generation and molecular generative models. Also served through OpenQDC. *Caveat: Only a public subset is openly downloadable.*
- **[MISATO](https://zenodo.org/records/7711953)** `CFD-LES, SEM` `19,443 complexes with MD + QM` `HDF5` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/7711953)
  <br>Couples curated experimental protein-ligand structures with explicit-water MD traces and semiempirical electronic properties, enabling dynamics-aware affinity and binding-site models (Nature Computational Science, May 2024).
- **[OC20-mAds / OC20-Slabs](https://github.com/facebookresearch/fairchem/blob/main/docs/catalysts/datasets/oc20_mads.md)** `Molecular-Dynamics` `21.8M + 18.3M frames` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/facebookresearch/fairchem/blob/main/docs/catalysts/datasets/oc20_mads.md)
  <br>New OC20 extensions released with Meta's UMA model to capture coverage and co-adsorption effects and clean-surface energetics; part of the UMA training mixture.
- **[OrbNet Denali](https://doi.org/10.6084/m9.figshare.14883867)** `DFT, CFD-RANS, CFD-LES` `2.3M conformers / 212,905 molecules` `EXTXYZ` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.6084/m9.figshare.14883867)
  <br>Paired ωB97X-D3/def2-TZVP and GFN1-xTB energies on near- and off-equilibrium geometries, enabling Δ-learning and semiempirical-to-DFT transfer for charged and drug-like species. Part of the OpenQDC collection.
- **[OrgReact](https://doi.org/10.6084/m9.figshare.31668682)** `CCSD(T), CFD-RANS` `9,649 reactions with reactant, product and TS geometries` `EXTXYZ, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.6084/m9.figshare.31668682)
  <br>New low-barrier organic reactions enumerated from Transition1x reactants (about 90% not in Transition1x), with IRC-verified TSs at ωB97X-D/def2-TZVP plus DeePHF-extrapolated CCSD(T)-level energies (Scientific Data, Jul 2026). Useful as an.
- **[QCDGE-CI](https://langroup.site/QCDGE_CI)** `CFD-LES, Benchmark` `259,184 molecules (up to 10 heavy atoms: C, N, O, F)` `HDF5, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://langroup.site/QCDGE_CI)
  <br>First large-scale dataset of ground-state minima paired with S0/S1 minimum-energy conical-intersection geometries (OM2/MRCI, benchmarked against CASSCF), a key missing ingredient for ML models of nonadiabatic photochemistry. Extends the QCDGE.
- **[QuantumPioneer](https://zenodo.org/records/20060606)** `CCSD(T), CFD-RANS` `348k species / 167k HAT TSs / >100M solvation values` `Parquet, CSV` `Open (direct) / MIT` `T2` &middot; [Data](https://zenodo.org/records/20060606)
  <br>Reaction-centered open-shell database with ωB97X-D/def2-SVP geometries, DLPNO-CCSD(T)-F12d single points, COSMO-RS solvation and TST kinetics for H-transfer chemistry (MIT Green group; JACS, Aug 2026). Fills the gap in radical thermochemistry, barrier.
- **[RadonPy Polymer Properties Dataset](https://github.com/RadonPy/RadonPy)** `MD-LAMMPS, GAFF2` `1,077 amorphous homopolymers` `CSV, LAMMPS` `Open (direct) / BSD-3-Clause` `T2` &middot; [Data](https://github.com/RadonPy/RadonPy) &middot; [Paper](https://doi.org/10.1038/s41524-022-00906-4)
  <br>All-atom classical molecular dynamics dataset of amorphous homopolymers calculated with LAMMPS/GAFF2 covering thermal conductivity, density, heat capacity, and refractive index.
- **[SPICE v2](https://zenodo.org/records/10975225)** `DFT-wB97M-D3BJ` `2.0M+ conformations` `HDF5` `Open (direct) / CC0-1.0` `T2` &middot; [Data](https://zenodo.org/records/10975225) &middot; [Paper](https://doi.org/10.1038/s41597-022-01882-6) &middot; [Code](https://github.com/openmm/spice-dataset)
  <br>Quantum-mechanical reference dataset of drug-like small molecules, peptides, solvated systems, and ion pairs at omegaB97M-D3(BJ)/def2-TZVPPD for training biomolecular and soft-matter MLIPs.
- **[tmQM](https://github.com/uiocompcat/tmQM)** `CFD-RANS, CFD-LES` `~108k transition-metal complexes` `EXTXYZ, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/uiocompcat/tmQM)
  <br>Canonical CSD-derived TMC dataset with GFN2-xTB geometries and TPSSh-D3BJ/def2-SVP energies, HOMO-LUMO gaps, dipoles and NBO charges; basis of tmQMg graphs and most inorganic-complex ML work. Listed on both OpenQDC and quantum-machine.org.

</details>

## 4. Microstructure, Phase-Field & Crystal Plasticity

Grain growth, solidification, spinodal decomposition, phase-field benchmarks, EBSD, and 3D microstructure volumes.

<details>
<summary><strong>Browse 11 verified datasets in Microstructure, Phase-Field & Crystal Plasticity</strong></summary>

- **[Inconel 718 3D Microstructure + Deformation](https://doi.org/10.5061/dryad.83bk3j9sj)** `EBSD` `~55 GB (3D EBSD + DIC)` `Other` `Open (direct) / BSD-3-Clause` `T2` &middot; [Data](https://doi.org/10.5061/dryad.83bk3j9sj)
  <br>TriBeam serial-sectioned 3D orientation map co-registered with high-resolution DIC strain and slip fields under tension, plus voxel and FE meshes. A rare ground truth for validating crystal-plasticity and microstructure-to-response ML models.
- **[LiFePO4 Phase-Field Benchmark (DTU)](https://doi.org/10.11583/DTU.25562364)** `Phase-Field, Cahn-Hilliard, CFD-LES` `1,100 trajectories / ~96 GB` `HDF5` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.11583/DTU.25562364)
  <br>Scientific Data benchmark of 2D spinodal decomposition trajectories over 10 domain sizes, 11 lithium concentrations and 10 random initializations, with baseline metrics and an out-of-distribution split. Links phase-field ML benchmarking to battery.
- **[Material Fracturing & Failure (LANL)](https://huggingface.co/datasets/smartFRACs/material_fracturing)** `Phase-Field` `400k phase-field cases × 5 materials + 90k FDEM (~5.3 TB)` `HDF5` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/smartFRACs/material_fracturing)
  <br>Scientific Data release of time-resolved crack evolution from randomized initial fracture patterns under uniaxial and biaxial tension, intended for foundation or surrogate models of material failure. By far the largest open fracture simulation corpus.
- **[Mechanical MNIST Cahn-Hilliard](https://github.com/elejeune11/Mechanical-MNIST-Cahn-Hilliard)** `Phase-Field, Cahn-Hilliard, FEM-FEniCS` `104,813 phase-field microstructures` `CSV, NPY-NPZ, PNG-TIFF` `Open (direct) / MIT` `T2` &middot; [Data](https://github.com/elejeune11/Mechanical-MNIST-Cahn-Hilliard) &middot; [Paper](https://doi.org/10.1016/j.commatsci.2021.110668)
  <br>Coupled Cahn-Hilliard phase-separation microstructure trajectories paired with finite-element large-deformation mechanical responses for training microstructure-to-property surrogates. *Caveat: Bulk data archives are hosted on OpenBU and linked from the repository README.*
- **[MICRO2D](https://arobertson38.github.io/MICRO2D)** `Phase-Field` `87,379 microstructures` `HDF5` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://arobertson38.github.io/MICRO2D)
  <br>Large, statistically diverse microstructure library from the Kalidindi group with effective properties computed over a range of phase contrast ratios. A go-to dataset for structure-property homogenization surrogates and microstructure generative.
- **[Microstructure Evolution Phase-Field (Sandia/MDF)](https://acdc.alcf.anl.gov/mdf/detail/microstructure_evolution_phase_field_v1.1/)** `Phase-Field` `4 phenomena (spinodal, PVD, dendrites, grain growth)` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://acdc.alcf.anl.gov/mdf/detail/microstructure_evolution_phase_field_v1.1/)
  <br>Materials Data Facility collection of microstructure evolution trajectories grouped by four phenomena (Desai, Shrivastava, Dingreville). One of the few open sources covering grain growth and dendritic solidification together, directly relevant to.
- **[NIST PFHub Phase-Field Benchmarks](https://pages.nist.gov/pfhub/)** `Phase-Field, Cahn-Hilliard, Allen-Cahn` `8 benchmark suites / 60+ solver submissions` `CSV, JSON, Other` `Open (direct) / NIST-PD` `T2` &middot; [Data](https://pages.nist.gov/pfhub/) &middot; [Paper](https://doi.org/10.1016/j.commatsci.2016.09.022) &middot; [Code](https://github.com/usnistgov/pfhub)
  <br>Community-verified benchmark problem definitions and reference simulation outputs for Cahn-Hilliard spinodal decomposition, Ostwald ripening, dendritic solidification, and grain growth.
- **[OPMD (Open Phase-field Microstructure Dataset)](https://zenodo.org/records/16756795)** `Phase-Field, Benchmark` `1,000 simulations × 200 frames` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/16756795)
  <br>Latin-hypercube sweep of four phase-field model parameters with fixed train/test/validation splits, released with a community study benchmarking ML strategies for phase-field problems (Dingreville, Voorhees et al., MSMSE 2024). A standard test bed for.
- **[PFM-Fracture](https://dataverse.harvard.edu/dataverse/PFM-Fracture)** `Phase-Field, Benchmark` `6,000 simulations / ~198 GB` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://dataverse.harvard.edu/dataverse/PFM-Fracture)
  <br>Boston University benchmark built from 1,000 random initial crack configurations under two boundary conditions and three energy splits, offered at full resolution and 128x128, with PINN, FNO and UNet baselines. Targets robustness of fracture.
- **[Strained Alloy Microstructure (Materials Cloud)](https://archive.materialscloud.org/record/2025.117)** `Phase-Field, Benchmark` `~34 GiB` `Other` `Open (direct) / MIT` `T2` &middot; [Data](https://archive.materialscloud.org/record/2025.117)
  <br>Simulations of coherent alloy decomposition across misfit strains for both forward evolution prediction and inverse inference of the misfit parameter (Milano-Bicocca). Adds elasticity-coupled phase-field data, which existing benchmarks mostly omit.
- **[Synthetic 3D Polycrystals + EVPFFT (Mangal & Holm)](https://data.mendeley.com/datasets/kt8hfg4t2p/1)** `Phase-Field` `54 microstructures (128³ voxels)` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://data.mendeley.com/datasets/kt8hfg4t2p/1)
  <br>Grain-wise microstructural descriptors paired with grain-averaged stress from elasto-viscoplastic FFT simulations of uniaxial tension (Data in Brief 2018; part two at 10.17632/nsfn6tw295.1). A small but frequently reused starting point for polycrystal.

</details>

## 5. Continuum Mechanics, FEM, Constitutive Models & Fracture

Stress-strain histories, elastoplasticity, hyperelasticity, RVE homogenization, fracture, and composite mechanics.

<details>
<summary><strong>Browse 5 verified datasets in Continuum Mechanics, FEM, Constitutive Models & Fracture</strong></summary>

- **[CrackMNIST](https://doi.org/10.5281/zenodo.18454958)** `CFD-LES` `8,794 DIC fields / 70,352 samples` `HDF5` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.5281/zenodo.18454958)
  <br>DLR dataset from eight fatigue experiments on AA2024, AA7475 and AA7010 with crack-tip segmentation masks and stress-intensity-factor and T-stress labels, packaged at three resolutions with a pip-installable loader (Scientific Data 2026). Rare.
- **[FEM-bench](https://github.com/elejeune11/FEM-bench)** `FEM, Continuum-Mechanics` `Multiple heterogeneous FEM suites (see repo)` `NPY-NPZ, CSV, Other` `Open (direct) / MIT` `T2` &middot; [Data](https://github.com/elejeune11/FEM-bench)
  <br>Benchmark suite of heterogeneous continuum-mechanics finite-element problems designed for evaluating neural operators and surrogate models under out-of-distribution geometry and loading shifts. *Caveat: Check repository releases for exact dataset archive sizes per sub-benchmark.*
- **[Luminary SHIFT datasets](https://huggingface.co/luminary-shift)** `FEM` `~5,200 crash + 1,300+ battery cases (multi-TB)` `VTK-VTU, Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/luminary-shift)
  <br>Luminary Cloud's growing family of parametric simulation datasets for 'physics AI'; the 2026 additions cover frontal crash of a morphed vehicle (time-resolved stress, strain and energy) and battery thermal management, both rare in open data. Access is.
- **[Mechanical MNIST](https://github.com/elejeune11/Mechanical-MNIST)** `FEM-FEniCS, Hyperelasticity` `70,000 heterogeneous FEM samples` `CSV, PNG-TIFF` `Open (direct) / MIT` `T2` &middot; [Data](https://github.com/elejeune11/Mechanical-MNIST) &middot; [Paper](https://doi.org/10.1016/j.eml.2020.100659)
  <br>Benchmark finite-element dataset of heterogeneous Neo-Hookean materials subjected to uniaxial, equibiaxial, shear, and confined-compression loading with full-field displacements and strain energy. *Caveat: Raw archives are distributed via OpenBU links documented in the repository.*
- **[SIFBench](https://huggingface.co/datasets/tgautam03/SIFBench)** `CFD-LES, Benchmark` `5M+ geometries / 37 scenarios` `Parquet, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/tgautam03/SIFBench)
  <br>Large tabular benchmark of FE-computed stress intensity factors for surface, corner and through cracks in plates and holes, with random forest, MLP and FNO baselines and a unified loader. Gives fracture-mechanics ML a standard regression benchmark at.

</details>

## 6. Multiphysics, CFD, Heat/Mass Transfer & Process Simulation

PDE surrogate benchmarks, coupled thermal-fluid simulations, and manufacturing process datasets.

<details>
<summary><strong>Browse 15 verified datasets in Multiphysics, CFD, Heat/Mass Transfer & Process Simulation</strong></summary>

- **[AirfRANS](https://github.com/Extrality/AirfRANS)** `CFD-RANS, OpenFOAM` `1,000 RANS simulations (~180k cells each)` `VTK-VTU` `Open (direct) / ODbL-1.0` `T2` &middot; [Data](https://github.com/Extrality/AirfRANS) &middot; [Paper](https://arxiv.org/abs/2212.07564)
  <br>High-Reynolds-number 2D incompressible RANS CFD simulations around NACA airfoils solved with OpenFOAM on unstructured meshes for testing mesh-based GNN and operator surrogates.
- **[APEBench](https://github.com/tum-pbs/apebench)** `CFD-LES, Benchmark` `46+ PDEs (procedural)` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/tum-pbs/apebench)
  <br>NeurIPS 2024 benchmark that couples a differentiable spectral reference solver with emulator training, so arbitrarily large datasets are generated on the fly rather than downloaded. Useful for controlled studies of rollout stability and.
- **[BubbleML 2.0](https://huggingface.co/datasets/hpcforge/BubbleML_2)** `Benchmark` `160+ simulations / ~2.55 TB` `HDF5, JSON` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/hpcforge/BubbleML_2)
  <br>Successor to BubbleML (NeurIPS 2023) released with the Bubbleformer forecasting model (NeurIPS 2025 spotlight), adding new fluids and flow-boiling configurations up to critical heat flux. The main open multiphase phase-change benchmark for neural.
- **[DrivAerML / AhmedML / WindsorML](https://huggingface.co/datasets/neashton/drivaerml)** `CFD, CFD-RANS, CFD-LES` `484 + 500 + 355 runs (~42 TB)` `CSV, VTK-VTU, Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/neashton/drivaerml)
  <br>Scale-resolving CFD on parametrically morphed DrivAer, Ahmed and Windsor bodies with surface/volume fields and force coefficients, now consolidated in the 'CAE ML Datasets' Hugging Face collection (cards updated Aug to Sep 2026). Widely used for.
- **[DrivAerNet++](https://dataverse.harvard.edu/dataverse/DrivAerNet)** `CFD, Benchmark` `8,000+ designs / ~39 TB` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://dataverse.harvard.edu/dataverse/DrivAerNet)
  <br>NeurIPS 2024 D&B dataset covering fastback, notchback and estateback car designs with 26 shape parameters, surface and volume fields, part annotations and renders. The largest open multimodal car CFD set and a standard benchmark for 3D aerodynamic.
- **[DrivAerStar](https://drivaerstar.github.io/)** `CFD, Benchmark` `12,000 simulations / ~20 TB` `VTK-VTU` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://drivaerstar.github.io/)
  <br>NeurIPS 2025 D&B dataset of industrial-grade car CFD (about 12M cells per case) hosted on Harvard Dataverse (doi:10.7910/DVN/UXVXQV). Used by the PhysicsNeMo-CFD surface uncertainty benchmark in release 26.08; dataset license not confirmed.
- **[FlowBench](https://huggingface.co/datasets/BGLab/FlowBench)** `DNS, CFD-LES` `10k+ samples / ~1.72 TB` `NPY-NPZ` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/BGLab/FlowBench)
  <br>Fully resolved simulations over procedurally generated shapes (harmonics, NURBS, skeleton) at up to 512x512 in 2D and 128^3 in 3D, aimed at geometry-aware neural operators. Complements car- and airfoil-specific sets with diverse generic geometries.
- **[HiLiftAeroML](https://huggingface.co/datasets/nvidia/HiLiftAeroML)** `CFD, CFD-RANS, CFD-LES` `1,800 LES runs / ~67 TB` `CSV, VTK-VTU, Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/nvidia/HiLiftAeroML)
  <br>NVIDIA, Cadence and Boeing release of scale-resolving LES on 300M to 500M cell adapted grids for a high-lift transport configuration, positioned as the first open high-fidelity high-lift CFD dataset for surrogate training. Complements the.
- **[LagrangeBench](https://github.com/tumaer/lagrangebench)** `Benchmark` `7 datasets / 8.4 GB` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/tumaer/lagrangebench)
  <br>NeurIPS 2023 D&B suite of 2D and 3D SPH flows (Taylor-Green, Poiseuille, lid-driven cavity, dam break) with JAX GNN baselines. The standard particle-based counterpart to grid PDE benchmarks.
- **[PDEBench](https://github.com/pdebench/PDEBench)** `Finite-Volume, Finite-Difference, CFD` `11 PDE benchmark suites (~10k+ trajectories)` `HDF5` `Open (direct) / MIT` `T2` &middot; [Data](https://github.com/pdebench/PDEBench) &middot; [Paper](https://arxiv.org/abs/2210.07182)
  <br>Standardized scientific ML benchmark covering 11 time-dependent and steady PDEs including compressible/incompressible Navier-Stokes, diffusion-reaction, Burgers, and Darcy flow. *Caveat: Data files are hosted on DaRUS and downloaded through the repository's download script.*
- **[PDEInvBench](https://huggingface.co/datasets/DabbyOWL/PDE_Inverse_Problem_Benchmarking)** `TEM, Benchmark` `>1.2M simulations / ~2.3 TB` `HDF5` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/DabbyOWL/PDE_Inverse_Problem_Benchmarking)
  <br>Benchmark for mapping observed solution fields back to physical parameters across five PDE systems, with in-distribution and two out-of-distribution evaluation tiers at multiple resolutions (TMLR 2026). Fills the inverse-problem gap that forward-only.
- **[SuperWing](https://huggingface.co/datasets/yunplus/SuperWing)** `CFD-RANS` `4,239 wings / 28,856 flow fields` `Parquet, NPY-NPZ` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/yunplus/SuperWing)
  <br>Tsinghua and TUM dataset of parameterized 3D wings with surface and volumetric RANS solutions for data-driven aerodynamic design. Already adopted in the NVIDIA PhysicsNeMo 26.08 AeroJEPA example; card updated Sep 2026.
- **[The Well](https://github.com/PolymathicAI/the_well)** `Spectral-DNS, Finite-Volume, Multiphysics-PDE` `15 TB across 16 physics datasets` `HDF5` `Open (direct) / CC-BY-4.0` `T2` &middot; [Data](https://github.com/PolymathicAI/the_well) &middot; [Paper](https://arxiv.org/abs/2412.00568)
  <br>Large-scale standardized collection of 16 multiphysics PDE simulation datasets spanning Rayleigh-Benard convection, turbulent radiative layers, viscoelastic fluids, acoustic scattering, and MHD. *Caveat: Full corpus is 15 TB; individual physics subsets can be downloaded separately via the CLI.*
- **[TIDE](https://huggingface.co/datasets/ydai17/TIDE)** `DNS, TEM, Benchmark` `134 trajectories / ~2.6 TB` `Zarr` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/ydai17/TIDE)
  <br>DNS corpus that varies one Navier-Stokes system along eight physics axes (15 configurations, 8 to 16 independent realizations each) with five benchmark tasks: forecasting, super-resolution, sparse reconstruction, pressure recovery and subgrid-stress.
- **[WAKESET](https://huggingface.co/datasets/ZacharyCB99/WAKESET)** `CFD, CFD-RANS` `1,091 RANS simulations / ~481 GB` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/ZacharyCB99/WAKESET)
  <br>Wake flow fields around an extra-large uncrewed underwater vehicle swept over speed (Re up to ~1.1e8) and turning angle, delivered as 128^3 volumetric grids plus planar slices with Python loaders. A 2026 open high-Re CFD set for surrogate modeling.

</details>

## 7. Experimental Validation & Characterization Benchmarks

Diffraction, microscopy, spectroscopy, thermochemistry, and mechanical testing benchmarks for validating simulations.

<details>
<summary><strong>Browse 46 verified datasets in Experimental Validation & Characterization Benchmarks</strong></summary>

- **[3DSC](https://github.com/aimat-lab/3DSC)** `TEM` `5,759 superconductors with structures` `CSV, CIF` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/aimat-lab/3DSC)
  <br>Links experimental critical temperatures from SuperCon to 3D crystal structures, enabling structure-aware Tc prediction instead of composition-only models; complements the listed MDR SuperCon.
- **[4D-STEM Diffraction Benchmark](https://doi.org/10.57760/sciencedb.nbsdc.00281)** `CFD-LES, 4D-STEM, Diffraction` `145k experimental + 29k simulated patterns` `JSON` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.57760/sciencedb.nbsdc.00281)
  <br>First large labelled benchmark of experimental 4D-STEM diffraction patterns with Bragg-disk annotations and acquisition metadata, plus baselines for disk detection and pattern analysis; code at github.com/Gaiya69-rgb/4D-ImageNet. Hosted on Science.
- **[AqSolDB](https://doi.org/10.7910/DVN/OVHAW8)** `Benchmark` `9,982 compounds` `CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.7910/DVN/OVHAW8)
  <br>Curated, deduplicated aqueous solubility (logS) reference with reliability groups and RDKit descriptors; the standard solubility benchmark used in TDC and many property-prediction papers, larger and cleaner than ESOL.
- **[Band Gap DB (ChemDataExtractor)](https://doi.org/10.6084/m9.figshare.14079863)** `DFT, TEM, SEM` `100,236 records` `JSON, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.6084/m9.figshare.14079863)
  <br>Largest literature-mined band gap set, a common experimental complement to DFT band gaps for ML; records keep the measurement temperature and source DOI. Code at github.com/QingyangDong-qd220/BandgapDatabase1.
- **[Battery Materials DB (ChemDataExtractor)](https://doi.org/10.6084/m9.figshare.11888115)** `Text-Mining` `292,313 records` `JSON, CSV, SQLite` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.6084/m9.figshare.11888115)
  <br>Flagship ChemDataExtractor auto-generated database and the most cited text-mined battery set; also the basis of BatteryBERT/BatteryDataExtractor work. Code at github.com/ShuHuang/batterydatabase.
- **[BatteryLife](https://github.com/Ruifeng-Tan/BatteryLife)** `Benchmark` `16 datasets / 990+ cells` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/Ruifeng-Tan/BatteryLife)
  <br>Harmonized battery-degradation benchmark (KDD 2025) that merges 16 lab and industrial cycling datasets, including MATR/Severson, CALCE, HUST and RWTH, into one schema with life labels (990 cells: 837 Li-ion, 95 Zn-ion, 31 Na-ion, 27 industrial CALB).
- **[CALiSol-23](https://doi.org/10.11583/DTU.c.6929599.v1)** `TEM` `13,825 measurements` `CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.11583/DTU.c.6929599.v1)
  <br>Largest open compilation of experimentally measured liquid-electrolyte conductivities, the standard training set for electrolyte formulation and conductivity models.
- **[Crystallography Open Database (COD)](https://www.crystallography.net/cod/)** `XRD, Neutron-Diffraction` `520,000+ experimental CIF structures` `CIF, SQLite, Web-API` `Open (direct) / CC0-1.0` `T2` &middot; [Data](https://www.crystallography.net/cod/) &middot; [Paper](https://doi.org/10.1093/nar/gkr900)
  <br>Open-access experimental crystal structure archive of inorganic, metal-organic, organometallic, and organic compounds in standardized CIF format for validating simulated crystal structures. *Caveat: Excludes biopolymers; structures can contain partial occupancies or disorder requiring preprocessing for DFT.*
- **[Curie/Néel Temperature DB (ChemDataExtractor)](https://doi.org/10.6084/m9.figshare.c.3954418)** `CFD-RANS, TEM, SEM` `39,822 records` `JSON, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.6084/m9.figshare.c.3954418)
  <br>First large auto-generated magnetic transition database (semi-supervised Snowball extraction, ~73% precision), widely used for Curie temperature ML; code at github.com/cjcourt/magdb.
- **[DSC & PSC Solar Cell DBs (ChemDataExtractor)](https://doi.org/10.6084/m9.figshare.13516238)** `Experimental` `660,881 records` `JSON` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.6084/m9.figshare.13516238)
  <br>Auto-generated device-level PV databases (PCE, Voc, Jsc, FF plus dyes, perovskites, electrodes); DSC part at doi 10.6084/m9.figshare.13516220. Complements the manually curated Perovskite Database Project already listed.
- **[EM3M](https://huggingface.co/datasets/UniParser/EM3M)** `CFD-LES, SEM` `5,091 micrographs / ~3M masks` `Parquet, PNG-TIFF` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/UniParser/EM3M)
  <br>Raw SEM micrographs contributed by 60+ institutions with about 3 million expert instance-segmentation masks and structured text descriptions, supporting microstructure segmentation, captioning and text-to-image generation; paper revised July 2026.
- **[Leash BELKA](https://polarishub.io/datasets/leash-bio/belka-v1)** `CFD-LES` `~133M molecules × 3 targets` `Parquet` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://polarishub.io/datasets/leash-bio/belka-v1)
  <br>Largest public protein-small-molecule binding dataset (Big Encoded Library for Chemical Assessment), released in full with read counts and controls after the NeurIPS 2024 Kaggle competition; key for large-scale binding and DEL-denoising models.
- **[LeMat-Synth](https://huggingface.co/datasets/LeMaterial/LeMat-Synth)** `LLM-Evaluation` `58k procedures / 81k papers` `Parquet` `Open (registration) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/LeMaterial/LeMat-Synth)
  <br>LLM/VLM-extracted synthesis protocols (text and figures) from arXiv, ChemRxiv and OMG papers, structured with an ontology covering 35 synthesis methods and 16 material classes; the authors call it the largest structured inorganic synthesis set. The HF. *Caveat: Gated Hugging Face dataset; requires free account approval to download.*
- **[LLM-Agent Thermoelectric Dataset](https://cmeg-iitr.github.io/thermoelectric_dataset)** `LLM-Evaluation` `27,822 records` `CSV, Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://cmeg-iitr.github.io/thermoelectric_dataset)
  <br>Multi-agent GPT-4.1 extraction of thermoelectric properties together with crystal class, space group and doping, normalized to common units; published in Computational Materials Science vol. 265 (2026). Larger and richer in structure fields than the.
- **[MassBank](https://massbank.eu/MassBank/)** `CFD-LES, Benchmark, Web-API` `~139k spectra` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://massbank.eu/MassBank/)
  <br>Open community mass-spectral library with versioned data releases on GitHub (v2026.03 in Apr 2026); a core public source behind MS/MS benchmarks and spectrum-to-structure models.
- **[MassSpecGym](https://huggingface.co/datasets/roman-bushuiev/MassSpecGym)** `CFD-LES, Benchmark` `231k MS/MS spectra / 29k molecules` `Parquet, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/roman-bushuiev/MassSpecGym)
  <br>NeurIPS 2024 benchmark built from curated experimental MS/MS libraries with scaffold-disjoint splits for de novo generation, retrieval and spectrum simulation; the reference benchmark for spectrum-to-structure models.
- **[MatKG](https://zenodo.org/records/10144972)** `CFD-LES, LLM-Evaluation` `~3.5M triples / 150k+ entities` `CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/10144972)
  <br>Largest open materials knowledge graph (Scientific Data 2024), linking materials to properties, applications, characterization and synthesis methods, with notebooks for Wikidata and Materials Project linking. A standard resource for KG-augmented LLMs.
- **[MOF-ChemUnity](https://github.com/AI4ChemS/MOF_ChemUnity)** `CFD-LES, TEM, Literature-Mining` `15,000+ MOFs (samples public)` `CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/AI4ChemS/MOF_ChemUnity)
  <br>LLM-built knowledge graph (JACS 2025) that resolves MOF names in papers to CSD crystal structures and joins synthesis, property and application statements with computed data; goes beyond L2M3 by cross-document linking. Full graph is withheld for. *Caveat: Full dataset is withheld; only sample subset is publicly released.*
- **[MPEA Mechanical Properties](https://doi.org/10.6084/m9.figshare.12642953)** `TEM, Benchmark` `1,545 records / 630 alloys` `CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.6084/m9.figshare.12642953)
  <br>The standard curated table of experimentally measured HEA/MPEA hardness, yield and ultimate strength, elongation and observed phases, with test temperature and processing; the usual benchmark for alloy property ML (GitHub mirror.
- **[NEMAD](https://www.nemad.org)** `TEM, LLM-Evaluation` `67,573 magnetic entries` `CSV, Web-API` `Public subset / Not-Stated` `T2` &middot; [Data](https://www.nemad.org)
  <br>LLM-extracted magnetic materials database (Nature Communications, Oct 2025) with ML-ready FM/AFM classification and Curie/Neel subsets at github.com/sumanitani/NEMAD-MagneticML; much larger and newer than the 2018 ChemDataExtractor Curie/Neel set. *Caveat: Only a public subset is openly downloadable.*
- **[NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/)** `Experimental` `40,000+ compounds` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://webbook.nist.gov/chemistry/)
  <br>Long-standing evaluated reference for gas-phase thermochemistry, reaction energetics, ion energetics and reference IR/EI-MS/UV-Vis spectra; widely scraped as ground truth for spectrum-to-structure and thermochemistry ML. Data last updated 2025.
- **[NIST ThermoML Archive](https://trc.nist.gov/ThermoML/)** `Experimental` `Journal-wide thermophysical data` `XML` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://trc.nist.gov/ThermoML/)
  <br>NIST TRC archive of experimentally measured densities, vapor pressures, phase equilibria, heat capacities and related properties in a standard machine-readable XML schema; a primary source for force-field fitting (e.g. OpenFF) and thermophysical.
- **[NIST TRC ThermoML Archive](https://trc.nist.gov/ThermoML.html)** `Calorimetry, Phase-Equilibria, Thermophysics` `Journal-wide curated archive (100k+ XML files)` `XML` `Open (direct) / NIST-PD` `T2` &middot; [Data](https://trc.nist.gov/ThermoML.html) &middot; [Paper](https://doi.org/10.1021/ci050469j)
  <br>IUPAC-standardized XML archive of critically evaluated experimental thermophysical and thermochemical property measurements (densities, enthalpies, phase equilibria, transport) for force-field validation.
- **[NIST/ARPA-E ISODB](https://adsorption.nist.gov/isodb/)** `Literature-Mining, Web-API` `~40k isotherms` `JSON, CSV, SQLite` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://adsorption.nist.gov/isodb/)
  <br>Curated literature compilation of measured adsorption isotherms with standardized adsorbent and adsorbate identifiers and a JSON API; the main experimental counterpart to simulated MOF adsorption data such as MOFX-DB and ODAC.
- **[nmrshiftdb2](https://nmrshiftdb.nmr.uni-koeln.de/)** `CFD-LES, NMR` `70k measured spectra / 272k structures` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://nmrshiftdb.nmr.uni-koeln.de/)
  <br>Long-running open, community-assigned NMR shift database; the classic training and test source for 13C/1H chemical-shift prediction and spectrum-to-structure models, complementary to the listed NMRexp.
- **[OBELiX](https://github.com/NRC-Mila/OBELiX)** `CFD-RANS, Benchmark` `599 measured conductivities` `CSV, CIF` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/NRC-Mila/OBELiX)
  <br>Curated benchmark pairing experimentally measured Li-ion conductivities with crystal structures and fixed splits (NRC Canada and Mila); fills the gap of experimental transport labels for structure-based battery-materials ML.
- **[OpenADMET CYP Inhibition / TDI](https://huggingface.co/datasets/openadmet/cyp-challenge-train-test)** `Experimental` `~10k compounds, 4 CYP isoforms` `Parquet, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/openadmet/cyp-challenge-train-test)
  <br>Octant-generated pIC50 and time-dependent-inhibition data for CYP1A2, CYP2C9, CYP2D6 and CYP3A4 from one consistent assay platform, released for the OpenADMET CYP blind challenge (launched 17 Aug 2026; test labels unblinded after 3 Nov 2026).
- **[OpenADMET PXR](https://huggingface.co/datasets/openadmet/pxr-challenge-train-test)** `Experimental` `11,362 compounds + 184 co-crystal structures` `Parquet, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/openadmet/pxr-challenge-train-test)
  <br>Largest open, single-assay PXR induction dataset (pEC50, Emax, counter-screen) plus 184 new PXR X-ray structures, released in full after the OpenADMET blind challenge closed on 1 Jul 2026; training split went public in Apr 2026. A rare prospective.
- **[OpenADMET-ExpansionRx](https://huggingface.co/datasets/openadmet/openadmet-expansionrx-challenge-data)** `CFD-LES` `>7,000 molecules, 9 endpoints` `CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/openadmet/openadmet-expansionrx-challenge-data)
  <br>Real drug-discovery ADMET data from Expansion Therapeutics' RNA-targeting programs (LogD, KSOL, HLM/MLM CLint, Caco-2 Papp and efflux, plasma/brain/muscle protein binding), fully released on 27 Jan 2026 after a 370+ participant blind challenge.
- **[ORD USPTO Grants (uspto-grants)](https://huggingface.co/datasets/open-reaction-database/ord-data/viewer/uspto-grants)** `Experimental` `1.77M reactions` `Parquet` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/open-reaction-database/ord-data/viewer/uspto-grants)
  <br>Resolves the USPTO-Reactions TODO. The Open Reaction Database merged its 489 monthly USPTO grant shards into one dataset (ord_dataset-1158e351757f315b93cbcbe7bc55f38e) in June 2026 and serves it from a Hugging Face mirror with per-reaction patent.
- **[Papyrus](https://zenodo.org/records/13787633)** `Experimental` `~60M activities / 1.27M compounds` `CSV, SQLite` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/13787633)
  <br>Standardized, deduplicated aggregation of ChEMBL, ExCAPE-DB and other sources with quality tiers (Papyrus++ for reproducible assays), ready for proteochemometric and QSAR modeling at scale.
- **[PERLA (Perovskite living DB)](https://nomad-lab.eu/prod/v1/gui/search/perovskite-solar-cells-database?upload_name=PERLA%20Seed&upload_name=PERLA%20Bot)** `Literature-Mining, LLM-Evaluation` `~17k device entries (NOMAD uploads, not yet formally published)` `JSON` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://nomad-lab.eu/prod/v1/gui/search/perovskite-solar-cells-database?upload_name=PERLA%20Seed&upload_name=PERLA%20Bot)
  <br>LLM-driven, self-updating extension of the Perovskite Database Project that continuously ingests new papers into NOMAD (code at github.com/FAIRmat-NFDI/perla), filling the post-2021 gap of the static Perovskite Database listed above.
- **[PLINDER](https://www.plinder.sh/)** `TEM` `1.34M PLI systems` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://www.plinder.sh/)
  <br>Largest annotated protein-ligand dataset with leakage-controlled splits (PL50, TIME, ECOD) and linked apo/predicted structures; now the standard training and evaluation resource for ML docking and co-folding models.
- **[PolyBench26](https://github.com/rlearsch/PolymerBenchmark2026)** `DFT, CFD-RANS, CFD-LES` `~250k datapoints / 8 properties` `CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/rlearsch/PolymerBenchmark2026)
  <br>Unified open benchmark mixing experimental glass transition temperatures (PolyMetriX) with DFT and MD properties, with tasks for data scaling, repeat-unit complexity and transfer to unseen copolymer architectures.
- **[PoseBusters Benchmark](https://zenodo.org/records/8278563)** `Benchmark` `428 + 85 complexes` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/8278563)
  <br>De facto benchmark and validity test suite for ML docking and co-folding (AF3, Boltz, Chai all report PoseBusters success rates), checking physical plausibility in addition to RMSD.
- **[Precursor Genome (A-Lab)](https://doi.org/10.5281/zenodo.21285546)** `CFD-LES, XRD` `1,035 reactions / 1,351 XRD scans` `JSON` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.5281/zenodo.21285546)
  <br>Pairwise solid-state reactions run autonomously by the Berkeley A-Lab, each with raw XRD, thermal profiles, recovered masses and expert-graded automated Rietveld phase fractions; a rare open record of failed and partial outcomes for learning reaction.
- **[ProteinGym](https://proteingym.org)** `Benchmark` `~2.7M variants / 217 DMS assays` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://proteingym.org)
  <br>Standard benchmark for protein language and fitness models with zero-shot and supervised leaderboards (v1.3 adds more baselines); complements the protein-design benchmarks already listed (PDBench, PDB-Struct).
- **[RamanBench](https://github.com/ml-lab-htw/RamanBench)** `Spectroscopy` `74 datasets / 325,668 spectra` `Parquet` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/ml-lab-htw/RamanBench)
  <br>Aggregates 74 public experimentally measured Raman datasets (16 released for the first time) behind one loader with standardized splits and a Hugging Face leaderboard; the companion raman-data package had grown to 93 datasets by its Sep 2026 release.
- **[RECOB](https://github.com/XieZikai/RECOB)** `CFD-LES, SEM, Benchmark` `16 optimization tasks` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/XieZikai/RECOB)
  <br>Optimization benchmark assembled only from physically measured campaign data, with provenance, constraints, validated learned oracles and measured-table replay; a successor to Olympus-style SDL benchmarks for evaluating Bayesian optimizers and agents.
- **[Refractive Index & Dielectric DB (ChemDataExtractor)](https://doi.org/10.6084/m9.figshare.12781142)** `DFT, Text-Mining` `~110k records` `JSON, CSV, SQLite` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.6084/m9.figshare.12781142)
  <br>Text-mined optical property set that fills a gap left by DFT databases for dielectric and optical materials screening.
- **[RhNet Gas Sorption in Polymers](https://github.com/Shorku/rhnet/tree/main/data)** `TEM, Literature-Mining` `~16k measurements / 107 polymers / 81 gases` `EXTXYZ, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/Shorku/rhnet/tree/main/data)
  <br>Literature-compiled experimental uptake of gases and vapors in polymers over wide pressure and temperature ranges, each row traceable to a source DOI and with predefined validation/test pairs; previously on the TODO list; fills the gap of experimental.
- **[Runs N' Poses](https://zenodo.org/records/14794785)** `TEM, Benchmark` `2,600 PLI systems` `Parquet, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/14794785)
  <br>Time-split, similarity-stratified benchmark showing that AF3-class co-folding models degrade on ligands and pockets unlike their training data; includes predictions and PoseBusters checks for major co-folding methods (Zenodo v6, Jan 2026). Standard.
- **[SciGlass](https://github.com/epam/SciGlass)** `Experimental` `~422k glass compositions` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/epam/SciGlass)
  <br>The largest compilation of measured glass properties (formerly a commercial product) now openly released; the standard training source for glass property models such as GlassNet and Tg/density/refractive index predictors.
- **[SureChEMBL Bulk Data](https://ftp.ebi.ac.uk/pub/databases/chembl/SureChEMBL/bulk_data/)** `Experimental` `Weekly snapshots (~17 GB Parquet + HDF5)` `HDF5, Parquet, PNG-TIFF` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://ftp.ebi.ac.uk/pub/databases/chembl/SureChEMBL/bulk_data/)
  <br>EMBL-EBI's open patent chemistry resource: compounds text- and image-mined from WIPO, USPTO, EPO, JPO and CNIPA full texts, linked to patents, sections and LeadMine gene/disease annotations. It now ships only as bulk snapshots (weekly since Aug 2026.
- **[Thermoelectric DB (ChemDataExtractor)](https://doi.org/10.6084/m9.figshare.19658787)** `TEM, LLM-Evaluation` `22,805 records` `JSON, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.6084/m9.figshare.19658787)
  <br>Rule-based counterpart to the 2026 LLM thermoelectric set; each property is tied to its measurement temperature, useful for comparing extraction methods.
- **[Toyota-Stanford-MIT Battery Cycle Life](https://data.matr.io/1/)** `TEM, Benchmark` `124+ LFP cells cycled to failure` `CSV` `Open (direct) / MIT` `T2` &middot; [Data](https://data.matr.io/1/)
  <br>The canonical early-prediction battery lifetime benchmark: full voltage, current and temperature traces for fast-charged LFP cells cycled to failure, the basis for most cycle-life ML papers and included as MATR in BatteryLife and BatteryML.

</details>

## 8. Programmatic APIs, Federation Standards & Live Databases

Query APIs, federated standards (OPTIMADE), and continuously updated simulation platforms.

<details>
<summary><strong>Browse 21 verified datasets in Programmatic APIs, Federation Standards & Live Databases</strong></summary>

- **[Atompack (LeMaterial)](https://huggingface.co/datasets/LeMaterial/Atompack)** `Materials-Platform` `553 GB (OMat24, MPtrj, MatPES, OC20, ...)` `HDF5, LMDB` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/LeMaterial/Atompack)
  <br>Hugging Face mirror of LeMat-Bulk, MatPES, MP-ALOE, MPtrj, OC20 S2EF and OMat24 in a single fast read-only format with a Python/Rust loader. Authors report about 24x faster shuffled reads than HDF5 and about 2.8x faster than packed LMDB, aimed at.
- **[CAS Common Chemistry](https://commonchemistry.cas.org/)** `CFD-LES, Web-API` `~500k substances` `Web-API` `Open (registration) / Not-Stated` `T2` &middot; [Data](https://commonchemistry.cas.org/)
  <br>Open subset of the CAS Registry (listed only as proprietary) with a free API for resolving CAS numbers, SMILES and InChI; handy for identifier normalization when building chemistry datasets. *Caveat: Requires registration, login, or an API key to download or query.*
- **[Chemotion Repository](https://www.chemotion-repository.net/)** `CFD-LES, Spectroscopy, NMR` `~24k datasets` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://www.chemotion-repository.net/)
  <br>KIT-hosted open repository of curated reactions with linked raw analytical spectra, each with a DOI; a growing source of experimental reaction and spectroscopy data for ML.
- **[ColabFit Exchange](https://materials.colabfit.org/)** `DFT, CFD-LES` `500+ MLIP datasets` `EXTXYZ, Parquet, Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://materials.colabfit.org/)
  <br>Largest open hub of DFT/CC datasets for fitting interatomic potentials (OpenKIM project), with a uniform schema and Hugging Face mirrors that include OC20/OC22, ODAC25 and MSR-ACC collections plus hundreds of smaller sets. An official colabfit-mcp.
- **[Garden (Globus Labs)](https://thegardens.ai/)** `Materials-Platform` `100+ models` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://thegardens.ai/)
  <br>NSF-funded hub for citable, runnable models; the first release focused on MLIPs (MACE, MatterSim, SevenNet) served through TorchSim on HPC endpoints such as ALCF. Complements the dataset hubs by giving one-line access to models for evaluating them.
- **[ICDD PDF-5+](https://www.icdd.com/pdf-5/)** `XRD, Diffraction` `~1.15M entries` `Web-API` `Proprietary / Proprietary` `T2` &middot; [Data](https://www.icdd.com/pdf-5/)
  <br>The industry-standard XRD phase-identification reference; the commercial baseline that open efforts such as opXRD, COD-derived simulated patterns and RRUFF are measured against. *Caveat: Proprietary or commercial-tier resource; check provider terms for academic or free-subset access.*
- **[ioChem-BD](https://www.iochem-bd.org/)** `Materials-Platform` `Not stated` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://www.iochem-bd.org/)
  <br>ICIQ/URV platform where groups publish full quantum chemistry outputs converted to CML alongside papers, exposed through REST and OAI-PMH; a large source of published reaction and catalysis calculations.
- **[Materials Commons](https://materialscommons.org/)** `Web-API` `179 published datasets` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://materialscommons.org/)
  <br>University of Michigan (PRISMS Center, DOE BES) repository for storing, annotating and publishing materials research datasets with DOIs, plus a Python API and CLI; a common home for structural-materials experimental data.
- **[Materials Project API](https://github.com/materialsproject/api)** `DFT-PBE, DFT-r2SCAN, VASP` `154,000+ inorganic materials (live database)` `Web-API, JSON, CIF` `Open (registration) / CC-BY-4.0` `T2` &middot; [Data](https://github.com/materialsproject/api) &middot; [Paper](https://doi.org/10.1063/1.4812323)
  <br>Programmatic REST and Python client (`mp-api`) for Materials Project covering 154k+ inorganic crystals, electronic band structures, elastic tensors, piezoelectricity, surfaces, and battery intercalation data. *Caveat: Requires a free Materials Project account and API key for programmatic queries.*
- **[MatNavi (NIMS)](https://mits.nims.go.jp/en/)** `Materials-Platform` `Not stated` `Web-API` `Proprietary / Proprietary` `T2` &middot; [Data](https://mits.nims.go.jp/en/)
  <br>NIMS umbrella portal whose structural-materials data sheets (creep, fatigue, corrosion) and CCT diagrams are among the few long-term experimental mechanical datasets for steels and superalloys; PoLyInfo (already listed) is one of its databases. *Caveat: Proprietary or commercial-tier resource; check provider terms for academic or free-subset access.*
- **[MolSSI QCArchive](https://qcarchive.molssi.org/)** `Materials-Platform` `Not stated` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://qcarchive.molssi.org/)
  <br>Server and client for storing and querying millions of QC results; its public ML server hosts ML training sets. QCPortal 0.71 released Oct 2026.
- **[MPContribs](https://contribs.materialsproject.org/)** `Web-API` `Not stated` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://contribs.materialsproject.org/)
  <br>Materials Project's platform where groups publish tabular, structure and attachment data keyed to MP materials, with DOIs and a Python client; a source of many smaller curated ML datasets not otherwise listed.
- **[MPDS / PAULING FILE](https://mpds.io)** `Literature-Mining, Web-API` `425k structures / 1.1M properties / 140k phase diagrams` `Web-API` `Proprietary / Proprietary` `T2` &middot; [Data](https://mpds.io)
  <br>Machine-readable access to the hand-curated PAULING FILE, the largest experimental inorganic database spanning structures, properties and phase diagrams; also sold by ASM International as the successor of its Alloy Phase Diagram Database and Pearson's. *Caveat: Proprietary or commercial-tier resource; check provider terms for academic or free-subset access.*
- **[NFDI4Chem Search Service](https://search.nfdi4chem.de/)** `NMR` `~152k datasets` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://search.nfdi4chem.de/)
  <br>Single entry point to MassBank spectra, Chemotion reactions, nmrXiv NMR and other NFDI chemistry repositories, useful for discovering experimental spectral data at scale.
- **[NIST Interatomic Potentials Repository](https://www.ctcms.nist.gov/potentials/)** `CFD-LES` `Not stated` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://www.ctcms.nist.gov/potentials/)
  <br>Long-running NIST collection of potential files with computed reference properties (iprPy/atomman), a standard baseline set for comparing ML potentials against classical ones.
- **[NOMAD Repository & Archive](https://about.nomad-lab.eu/)** `DFT, MD, Electronic-Structure` `19M+ parsed entries (live archive)` `Web-API, JSON, HDF5` `Open (direct) / CC-BY-4.0` `T2` &middot; [Data](https://about.nomad-lab.eu/) &middot; [Paper](https://doi.org/10.21105/joss.05388) &middot; [Code](https://github.com/nomad-coe/nomad)
  <br>FAIRmat open repository and normalized schema archive hosting raw input/output files from 60+ atomistic and electronic-structure simulation codes (VASP, QE, FHI-aims, CP2K, LAMMPS) plus experimental ELN records.
- **[OpenKIM](https://openkim.org/)** `MD-LAMMPS, Web-API` `1,532 models` `ASE-DB, LAMMPS, Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://openkim.org/)
  <br>Curated, verified repository of classical and ML potentials with automated Crystal Genome property tests, useful as an evaluation reference for MLIPs. Active in 2026: MACE-MP-0a and PolyMLP portable models, new Gibbs free energy and thermal expansion.
- **[OPTIMADE Federated Materials API](https://www.optimade.org/)** `Federated-API, DFT, Experimental` `20+ federated providers / 10M+ structures` `Web-API, JSON` `Open (direct) / MIT` `T2` &middot; [Data](https://www.optimade.org/) &middot; [Paper](https://doi.org/10.1038/s41597-021-00974-z) &middot; [Code](https://github.com/Materials-Consortia/OPTIMADE)
  <br>Open REST API specification and live provider registry unifying queries across 20+ major materials databases (Materials Project, NOMAD, Materials Cloud, AFLOW, OQMD, COD, Alexandria, JARVIS). *Caveat: Individual upstream providers apply their own data licenses and rate limits.*
- **[optimade-maker](https://github.com/materialscloud-org/optimade-maker)** `Web-API` `Not stated` `JSON, CIF` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/materialscloud-org/optimade-maker)
  <br>Turns static CIF/structure archives into OPTIMADE-compliant APIs; the 2026 paper describes automatic APIs for contributed Materials Cloud Archive datasets and OPTIMADE pipelines for CSD and ICSD (Digital Discovery, preprint Mar 2026); v1.0.0 released.
- **[Pistachio (NextMove)](https://www.nextmovesoftware.com/pistachio.html)** `Materials-Platform` `21M+ reactions` `Web-API` `Proprietary / Proprietary` `T2` &middot; [Data](https://www.nextmovesoftware.com/pistachio.html)
  <br>Reference only: the commercial successor to the open USPTO-Lowe extraction and the most common closed training set behind industrial retrosynthesis models; useful context next to Reaxys and CAS in the proprietary table. *Caveat: Proprietary or commercial-tier resource; check provider terms for academic or free-subset access.*
- **[SpringerMaterials](https://materials.springer.com)** `Materials-Platform` `Not stated` `Web-API` `Proprietary / Proprietary` `T2` &middot; [Data](https://materials.springer.com)
  <br>Expert-curated reference platform covering crystal structures, property values and binary/ternary phase diagrams, including the Landolt-Boernstein series and MSI Eureka collections; a common source of curated experimental values for alloy and. *Caveat: Proprietary or commercial-tier resource; check provider terms for academic or free-subset access.*

</details>

## 9. AI Agents, Scientific LLM & Multimodal Simulation Benchmarks

Evaluations and datasets for scientific reasoning, tool use, and simulation workflows.

<details>
<summary><strong>Browse 37 verified datasets in AI Agents, Scientific LLM & Multimodal Simulation Benchmarks</strong></summary>

- **[AtomWorld](https://github.com/theAfish/AtomWorldBench)** `CFD-LES, Benchmark, LLM-Evaluation` `10 CIF-editing actions (generator)` `HDF5, JSON, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/theAfish/AtomWorldBench)
  <br>Verifiable benchmark asking LLMs to add, move, remove, swap or rotate atoms and build supercells in CIF files, probing the structural reasoning needed for LLM-driven crystal generation.
- **[AutoMat](https://github.com/JHU-CLSP/AutoMat)** `AI-Benchmark` `85 claims / 10 papers (74 public)` `Parquet` `Open (registration) / Not-Stated` `T2` &middot; [Data](https://github.com/JHU-CLSP/AutoMat)
  <br>Tests whether coding agents can reproduce specific numerical claims from published computational materials papers end to end; the best agent setup reaches 54.1% success. Data on Hugging Face (jhu-clsp/AutoMat), revised in Sept 2026. *Caveat: Requires registration, login, or an API key to download or query.*
- **[ChEBI-20](https://github.com/cnedwards/text2mol)** `LLM-Evaluation` `33,010 molecule-text pairs` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/cnedwards/text2mol)
  <br>The canonical molecule captioning and text-based molecule generation dataset used by MolT5, BioT5, Mol-Instructions and most chemistry LLM papers; a de facto standard.
- **[ChemBench](https://huggingface.co/datasets/jablonkagroup/ChemBench)** `LLM-Evaluation, Chemistry, Materials-Science` `2,788 curated QA tasks` `JSON, Parquet` `Open (direct) / MIT` `T2` &middot; [Data](https://huggingface.co/datasets/jablonkagroup/ChemBench) &middot; [Paper](https://arxiv.org/abs/2404.01475) &middot; [Code](https://github.com/lamalab-org/chembench)
  <br>Automated evaluation benchmark of 2,700+ curated question-answer tasks across chemistry, materials science, spectroscopy, and computational modeling designed to evaluate LLMs and scientific agents.
- **[ChemEval](https://huggingface.co/datasets/Ooo1/ChemEval)** `CFD-LES, Benchmark` `62 tasks / 5,120 examples` `Parquet` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/Ooo1/ChemEval)
  <br>Four-level, 13-dimension chemistry evaluation (25 tasks adapted from public data, 37 built with domain experts), expanded with a multimodal split for its ICLR 2026 version.
- **[ChemIQ](https://github.com/oxpig/ChemIQ)** `CFD-LES, NMR` `816 questions` `JSONL` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/oxpig/ChemIQ)
  <br>Short-answer (not multiple-choice) questions on graph interpretation, SMILES to IUPAC, NMR-based structure elucidation and SAR, each with an explicit verification method; a widely cited test of reasoning-model chemistry ability from Oxford OPIG.
- **[ChemRxivQuest](https://huggingface.co/datasets/Bocklitz-Lab/ChemQuests)** `Literature-Mining` `952 QA pairs (151 preprints)` `JSONL, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/Bocklitz-Lab/ChemQuests)
  <br>ChemRxivQuest: Chem literature QA. Curated materials simulation dataset.
- **[ChemToolBench](https://huggingface.co/datasets/RadiCat/ChemToolBench)** `LLM-Evaluation` `137 tools` `JSON` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/RadiCat/ChemToolBench)
  <br>Training and evaluation data for LLM tool learning over 137 chemistry/materials tools (CheMatAgent); used as the standard testbed by later tool-RL papers such as arXiv 2608.30952.
- **[CO2 Reduction Electrocatalyst Corpus](https://doi.org/10.57760/sciencedb.13290)** `Text-Mining, Benchmark, LLM-Evaluation` `6,985 expert records + LLM corpus` `JSON, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.57760/sciencedb.13290)
  <br>One of the few open text-mined catalysis datasets, pairing a human benchmark corpus with an LLM-extended corpus (doi 10.57760/sciencedb.13292) and structured catalyst synthesis steps (10.57760/sciencedb.13293).
- **[CrystaLLM CIF Corpus](https://zenodo.org/records/10642388)** `Benchmark, LLM-Evaluation` `2.28M CIFs` `CIF` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://zenodo.org/records/10642388)
  <br>Ready-to-use text corpus and benchmark splits for training autoregressive LLMs on the CIF format (CrystaLLM, Nature Communications 2024); a common baseline for LLM crystal-generation benchmarks.
- **[ether0 Benchmark](https://huggingface.co/datasets/futurehouse/ether0-benchmark)** `CFD-LES, Benchmark` `325 questions` `Parquet` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/futurehouse/ether0-benchmark)
  <br>FutureHouse test set for the ether0 RL-trained chemistry model where every answer is a molecule checked by programmatic verifiers (reaction prediction, constrained design, solubility edits, IUPAC to SMILES, safety/ADME MCQs); reward functions are open.
- **[FrontierScience](https://huggingface.co/datasets/openai/frontierscience)** `Benchmark` `160 gold questions` `Parquet, JSON` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/openai/frontierscience)
  <br>OpenAI's expert-level science benchmark with an olympiad track (IChO-level problems) and a rubric-graded research track; chemistry is a large share of the open gold set and it is now a standard frontier-model reporting benchmark.
- **[HLE Gold Bio/Chem](https://huggingface.co/datasets/futurehouse/hle-gold-bio-chem)** `Literature-Mining` `Validated HLE subset` `Parquet` `Open (registration) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/futurehouse/hle-gold-bio-chem)
  <br>FutureHouse audit found about 29% of HLE text-only chemistry/biology answers conflict with the literature; this gold subset keeps only questions that passed expert and agent validation, making it the cleaner way to report HLE chemistry. *Caveat: Requires registration, login, or an API key to download or query.*
- **[JARVIS-Leaderboard](https://pages.nist.gov/jarvis_leaderboard/)** `DFT, Benchmark` `322 benchmarks` `JSON, CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://pages.nist.gov/jarvis_leaderboard/)
  <br>NIST community benchmark covering ML property prediction, electronic structure, force fields, quantum computing and experiments in one place. JARVIS-DFT and Matbench Discovery are listed, but this broader leaderboard is not.
- **[LABBench2](https://huggingface.co/datasets/EdisonScientific/labbench2)** `CFD-LES, Literature-Mining` `~1,900 tasks` `Parquet, PNG-TIFF` `Open (registration) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/EdisonScientific/labbench2)
  <br>Successor to the already listed LAB-Bench from Edison Scientific (FutureHouse spin-out) with new LitQA3, ProtocolQA2, FigQA2/TableQA2 (image and PDF variants), PatentQA and cloning tasks; biology-centred; listed as the LAB-Bench update. *Caveat: Requires registration, login, or an API key to download or query.*
- **[LabSafety Bench](https://huggingface.co/datasets/yujunzhou/LabSafety_Bench)** `AI-Benchmark` `765 MCQs + 3,128 open tasks` `Parquet` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/yujunzhou/LabSafety_Bench)
  <br>Safety-critical evaluation for lab-assistant and self-driving-lab agents, published in Nature Machine Intelligence (doi:10.1038/s42256-025-01152-1) and updated in Feb 2026.
- **[LAMBench](https://www.aissquare.com/openlam?tab=Benchmark)** `CFD-LES, Benchmark` `Materials + molecules + catalysis` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://www.aissquare.com/openlam?tab=Benchmark)
  <br>Scores large atomistic models on force-field generalizability, domain property calculations, efficiency and MD stability. Complements the listed LAMBench-TrainingSet-v1.
- **[LeMat-GenBench](https://huggingface.co/spaces/LeMaterial/LeMat-GenBench)** `AI-Benchmark` `12+ generative models` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/spaces/LeMaterial/LeMat-GenBench)
  <br>Standardized metrics (stability, novelty, diversity and related measures) and a public leaderboard for inorganic crystal generators; public leaderboard launched Feb 2026 (paper Dec 2025, v2 Jan 2026).
- **[Matbench Discovery](https://github.com/janosh/matbench-discovery)** `MLIP-Benchmark, DFT-PBE, Phonons` `256,963 WBM test structures + phonon suite` `JSON, CSV, EXTXYZ` `Open (direct) / MIT` `T2` &middot; [Data](https://github.com/janosh/matbench-discovery) &middot; [Paper](https://doi.org/10.1038/s42256-025-01055-1)
  <br>Standardized evaluation framework and WBM test benchmark assessing universal MLIPs on high-throughput crystal stability discovery, geometry relaxation, and phonon thermal conductivity.
- **[MatCha](https://huggingface.co/datasets/FreedomIntelligence/MatCha)** `Diffraction, Benchmark, LLM-Evaluation` `1,500 questions / 21 tasks` `JSON` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/FreedomIntelligence/MatCha)
  <br>EMNLP 2025 multimodal benchmark spanning four stages of materials research (microscopy, diffraction, spectra and more); shows large gaps between MLLMs and human experts on characterization images.
- **[MaterialFigBench](https://huggingface.co/datasets/omron-sinicx/MaterialFigBench)** `Diffraction` `137 problems` `PNG-TIFF` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/omron-sinicx/MaterialFigBench)
  <br>Textbook-derived multimodal problems that require reading phase diagrams, stress-strain curves, Arrhenius plots and diffraction patterns, with expert-defined answer ranges for numerical answers.
- **[MatQnA](https://huggingface.co/datasets/richardhzgg/matQnA)** `XRD, TEM, SEM` `4,968 QA pairs` `Parquet` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/richardhzgg/matQnA)
  <br>Multiple-choice and open questions on interpreting real characterization data across ten techniques, complementing MaCBench for vision-language evaluation in materials.
- **[MatSciFig](https://huggingface.co/datasets/CMEG-IITR/MatSciFig)** `Literature-Mining, LLM-Evaluation` `391,606 panel image-text pairs / 14,810 papers` `Parquet` `Open (registration) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/CMEG-IITR/MatSciFig)
  <br>Large multimodal corpus of figure sub-panels with sub-captions, a 19-class visualization taxonomy and LLM-written scientific summaries, built for training and evaluating vision-language models on materials literature; a companion MaterialScope. *Caveat: Requires registration, login, or an API key to download or query.*
- **[MatSciKB](https://github.com/BangLab-UdeM-Mila/NLP4MatSci-HoneyComb/blob/main/honeycomb_framework/recall_layer/databases/knowledge_base.json)** `AI-Benchmark` `~28k entries` `JSON` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/BangLab-UdeM-Mila/NLP4MatSci-HoneyComb/blob/main/honeycomb_framework/recall_layer/databases/knowledge_base.json)
  <br>Resolves the MatSciKB TODO. The knowledge base behind the HoneyComb agent (EMNLP 2024 Findings) is shipped as a 50 MB JSON in the BangLab repo; the public file holds about 28,000 entries across 15 categories (arXiv abstracts, textbook passages, QA.
- **[MatSKRAFT Knowledge Base](https://doi.org/10.5281/zenodo.17064278)** `CFD-LES, LLM-Evaluation` `509,281 entries` `CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://doi.org/10.5281/zenodo.17064278)
  <br>Table-mined database built with constraint-aware GNNs rather than LLMs, covering 18 properties and about 104K compositions missing from INTERGLAD/SciGlass; paper v2 appeared July 2026. Useful both as property training data and as a table-extraction.
- **[MatToolBench](https://github.com/meiwu5/MatToolBench)** `Benchmark` `186 tasks across 10 tools` `Other` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/meiwu5/MatToolBench)
  <br>Real-environment benchmark where multimodal agents drive professional materials software (Jade, VESTA, DigitalMicrograph, Materials Studio, OriginPro) and query MP, OQMD and OPTIMADE inside a Windows VM; the public repo holds about 186 tasks (the. *Caveat: Some tasks or workflows depend on licensed third-party software.*
- **[MatTools](https://huggingface.co/datasets/SiyuLiu/MatTools)** `LLM-Evaluation` `~69k QA pairs + 138 tasks` `JSON` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/SiyuLiu/MatTools)
  <br>Evaluates whether LLMs can answer pymatgen questions and write executable materials-simulation code verified by automatic checkers, a direct test of materials-coding competence.
- **[MLIP Arena](https://huggingface.co/spaces/atomind/mlip-arena)** `DFT, Benchmark` `7 task types` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/spaces/atomind/mlip-arena)
  <br>Open benchmark that tests foundation MLIPs on physical behaviour (reactivity, stability under extreme conditions, thermodynamic properties) rather than DFT error alone; NeurIPS 2025 Datasets and Benchmarks spotlight, package v0.2.0 in Mar 2026.
- **[MolDesignBench](https://huggingface.co/datasets/LG-AI-Research/MolDesignBench)** `AI-Benchmark` `2,000 tasks / 17 tools` `JSONL` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/LG-AI-Research/MolDesignBench)
  <br>Scenario-grounded design tasks that mix narrative requirements with explicit property and functional-group constraints, including deliberately infeasible specs the agent must flag; the best model succeeds on roughly 43% of cases.
- **[MolLangBench](https://huggingface.co/datasets/ChemFM/MolLangBench)** `CFD-LES, Benchmark, LLM-Evaluation` `~34.6k examples` `Parquet` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/ChemFM/MolLangBench)
  <br>ICLR 2026 benchmark with deterministic, cheminformatics-checked labels that tests whether LLMs and VLMs can parse and manipulate molecular structure from text and images; frontier models still fail many simple editing and generation tasks.
- **[MolPuzzle](https://huggingface.co/datasets/kguo2/MolPuzzle_data)** `CFD-LES, SEM, NMR` `217 puzzles / 23,678 QA pairs` `CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/kguo2/MolPuzzle_data)
  <br>NeurIPS 2024 staged benchmark that walks LLMs through formula analysis, spectrum interpretation and full molecule assembly, a key reference point for spectra-to-structure reasoning.
- **[ORDerly](https://figshare.com/articles/dataset/ORDerly_chemical_reactions_condition_benchmarks/23298467)** `Benchmark` `3 benchmark tasks (cleaned USPTO-in-ORD)` `Parquet` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://figshare.com/articles/dataset/ORDerly_chemical_reactions_condition_benchmarks/23298467)
  <br>Reproducible cleaning of the ~1.7M USPTO reactions in ORD into forward, retro and the first open reaction-condition prediction benchmark, with non-USPTO test sets for generalization; the pip-installable pipeline.
- **[Polaris Hub](https://polarishub.io/)** `Benchmark, Web-API` `Not stated` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://polarishub.io/)
  <br>Community hub that hosts curated, versioned drug-discovery benchmarks with standard splits and evaluation (e.g. BELKA-v1, Biogen ADME, RxRx3-core, Runs N' Poses, ASAP antiviral challenge), accessed through an open Python client.
- **[PolyIE](https://github.com/jerry3027/PolyIE)** `Benchmark, LLM-Evaluation` `146 annotated papers` `JSONL` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/jerry3027/PolyIE)
  <br>First expert-annotated SciIE benchmark for polymers (materials, properties, values, conditions plus relations), used to evaluate LLM extractors that build databases like Polymer Scholar.
- **[SciAgentGym](https://github.com/CMarsRover/SciAgentGYM)** `AI-Benchmark` `259 tasks / 1,780 tools` `JSON` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://github.com/CMarsRover/SciAgentGYM)
  <br>Executable tool environment plus tiered SciAgentBench tasks for long-horizon scientific workflows, including chemistry and materials toolsets and multimodal cases; accepted at ICML 2026.
- **[Therapeutics Data Commons (TDC)](https://tdcommons.ai/)** `Benchmark, Web-API` `66 datasets / 22 ADMET benchmarks` `Web-API` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://tdcommons.ai/)
  <br>Most widely used unified loader and leaderboard for molecular ADMET and drug-discovery tasks; its ADMET Benchmark Group is the standard comparison point for molecular property models.
- **[TOMG-Bench](https://huggingface.co/datasets/phenixace/S2-TOMG-Bench)** `CFD-LES, LLM-Evaluation` `45k test samples` `CSV` `Open (direct) / Not-Stated` `T2` &middot; [Data](https://huggingface.co/datasets/phenixace/S2-TOMG-Bench)
  <br>Covers molecule editing, optimization (LogP, MR, QED) and constraint-based custom generation scored with RDKit, plus an instruction-tuning set; widely used to compare chemistry LLMs on generation rather than retrieval.

</details>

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
