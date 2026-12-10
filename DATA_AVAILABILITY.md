# Data and artifact availability

## Publication and archived software

- [ChemRxiv preprint and supporting information](https://doi.org/10.26434/chemrxiv.15013732/v1) (version 1, posted 10 December 2026).
- [Zenodo research software archive](https://doi.org/10.5281/zenodo.24977446) (version 1.0.0, released 8 December 2026).

The versioned archive contains the computational notebooks, selected results and figure-rendering workflow described here.

## External sources

| Source | Use |
|---|---|
| OMC25 | Periodic molecular-crystal configurations and recorded DFT reference energies. The analysis used the verified archive member `train/data0003.aselmdb`; source metadata are in [omc25_source.json](manifests/omc25_source.json). |
| Seventh Cambridge CSP Blind Test | SI-C structural candidate archive for the XXXI and XXXII case studies in Notebook 07. These case studies are not a comprehensive reference-energy benchmark. |
| SSSP 1.3.0 PBE Efficiency | Pseudopotentials for the independent Quantum ESPRESSO calculations. |
| MACE-OFF23 Small and MACE-MP-0 Small | Pretrained interatomic potentials used in Notebooks 06 and 07. |

The notebooks record source identifiers, model fingerprints, and computational settings. Obtain third-party materials from their original providers.

## Available research records

The [results directory](results/) contains 23 selected research records, including the original aggregate source files for Figures 1–4, notebook-output extracts for Figures 5–6, benchmark summaries, independent DFT reports, and Cambridge energy and force diagnostics. The [figures directory](figures/) contains the six manuscript figures and original provenance manifests.

See the [artifact inventory](ARTIFACT_INVENTORY.md) for the available and excluded files. Raw third-party structures and reference-energy tables, model weights, pseudopotentials, full intermediate records, and raw DFT inputs and outputs are not distributed here. Full computational reproducibility has not been established.

## Licensing

The repository's MIT license covers original software and documentation. Third-party datasets, model weights, structural data and pseudopotentials retain their original licensing terms. Redistribution of additional source-dependent artifacts is subject to those terms.
