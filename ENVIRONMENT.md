# Recorded computational environments

## Scope and interpretation

The seven notebooks were developed across several Google Colab sessions and more than one runtime configuration. This file records observed environments from saved notebook outputs; it is **not** a claim that one unified, fully pinned environment has been reconstructed or that every notebook can currently be rerun from a clean installation.

Do not combine every package version below into one environment. Some versions belong to different stages, and the notebooks document package-installation and compatibility changes.

## Notebook 01: initial CPU environment

The saved environment manifest records:

- Python 3.13.16
- PyTorch 2.11.0+cpu
- NumPy 2.1.3
- pandas 2.2.3
- ASE 3.29.0
- SciPy 1.16.3
- scikit-learn 1.6.1
- Matplotlib 3.10.0
- huggingface-hub 1.33.0
- CUDA unavailable

Later Notebook 01 cells separately verified ASE 3.29.0, ase-db-backends 0.11.0, and LMDB 3.0.0. Other cells installed or checked RDKit, ijson, pymatgen, and oxtalign. These are cell-specific additions, not proof of one clean dependency resolution.

## Notebooks 02–03: geometry, ranking, and atomistic validation

A saved Notebook 02 environment check records Python 3.13.18 with:

- NumPy 2.1.3
- pandas 2.2.3
- SciPy 1.16.3
- Matplotlib 3.10.0
- ASE 3.29.0
- LMDB 3.0.0
- scikit-learn 1.6.1

Notebook 03 separately records Python 3.13.18, ASE 3.29.0, ase-db-backends 0.11.0, LMDB 3.0.0, and pymatgen 2026.10.24.

The notebooks also use RDKit, NetworkX, and other supporting packages in particular analyses. Consult the relevant notebook cells for the exact installation and verification sequence rather than assuming all optional packages were installed together.

## Notebooks 06–07: pretrained MACE inference

The saved GPU environment checks record:

- Python 3.13.16
- PyTorch 2.14.1+cu130
- CUDA build 13.0
- NVIDIA Tesla T4 GPU (approximately 14.56 GiB reported memory)
- MACE-Torch 0.3.17
- e3nn 0.4.4
- ASE 3.29.0

Notebook 07's dispersion-comparator work additionally records torch-dftd 0.5.3. The notebook documents a separate pymatgen compatibility investigation and repair; do not infer a universal pymatgen pin from that sequence.

The pretrained model checkpoints are not included in this repository. Their identities, hashes, precision settings, and source locations are recorded in the notebooks and saved research manifests. MACE-OFF23 has its own Academic Software License; review the model's current terms before use.

## Notebook 03: periodic DFT software and settings

The independent fixed-geometry calculations used a CPU build of Quantum ESPRESSO 7.6 and SSSP 1.3.0 PBE Efficiency pseudopotentials. The saved inputs use PBE with D3 dispersion (D3 implementation version 3), Gamma-centred 3×3×3 sampling, and paired cutoff checks at 60/600 Ry and 80/800 Ry for wavefunction/charge-density cutoffs.

These are the recorded calculation settings, not a claim of exhaustive basis-set or k-point convergence, variable-cell relaxation, or a fully converged independent polymorph energy benchmark. The scientific limitations are described in Notebook 03 and the manuscript materials.

## Reproduction guidance

1. Use the notebook-specific environment checks and installation cells as the primary record.
2. Keep CPU Quantum ESPRESSO and GPU MACE workflows separate.
3. Preserve the recorded model, pseudopotential, input, output, and structure hashes when reconstructing an environment.
4. Do not run all cells blindly in sequence. Some cells intentionally stop when an artifact already exists, require a mounted Google Drive, require a T4 GPU, or depend on large external data and model downloads.
5. Reconstruct and test a clean, notebook-specific environment before publishing a lock file or claiming end-to-end reproducibility.

A complete fresh-environment rerun and one project-wide pinned lock file have not been established.
