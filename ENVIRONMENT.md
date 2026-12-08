# Recorded computational environments

## Runtime configurations

The notebooks were developed across multiple Google Colab sessions. The versions below describe individual recorded environments, not a unified dependency specification.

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

Later Notebook 01 cells separately verified ASE 3.29.0, ase-db-backends 0.11.0, and LMDB 3.0.0. Other cells installed or checked RDKit, ijson, pymatgen, and oxtalign. These packages were recorded in separate installation and verification steps.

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

The notebooks also use RDKit, NetworkX, and other supporting packages in particular analyses. The relevant notebook cells record their installation and verification sequences.

## Notebooks 06–07: pretrained MACE inference

The saved GPU environment checks record:

- Python 3.13.16
- PyTorch 2.14.1+cu130
- CUDA build 13.0
- NVIDIA Tesla T4 GPU (approximately 14.56 GiB reported memory)
- MACE-Torch 0.3.17
- e3nn 0.4.4
- ASE 3.29.0

Notebook 07 also records torch-dftd 0.5.3 for dispersion comparisons and a separate pymatgen compatibility investigation.

The pretrained model checkpoints are not included in this repository. Their identities, hashes, precision settings, and source locations are recorded in the notebooks and saved research manifests. MACE-OFF23 has its own Academic Software License; review the model's current terms before use.

## Notebook 03: periodic DFT software and settings

The independent fixed-geometry calculations used a CPU build of Quantum ESPRESSO 7.6 and SSSP 1.3.0 PBE Efficiency pseudopotentials. The saved inputs use PBE with D3 dispersion (D3 implementation version 3), Gamma-centred 3×3×3 sampling, and paired cutoff checks at 60/600 Ry and 80/800 Ry for wavefunction/charge-density cutoffs.

The calculations assess numerical stability at fixed geometries; exhaustive basis-set and k-point convergence and variable-cell relaxation were not established.

## Execution requirements

CPU Quantum ESPRESSO and GPU MACE workflows require separate runtime configurations. Consult the installation cells and recorded source, model, pseudopotential and input/output hashes for each notebook. Some cells require mounted Google Drive storage, substantial downloads, or existing checkpoints and will stop to prevent overwriting artifacts.

The separate plotting environment is specified in [scripts/requirements-figures.txt](scripts/requirements-figures.txt). See [scripts/README.md](scripts/README.md) for its verified rendering test. A unified dependency lock and complete fresh-environment computational rerun have not been established.
