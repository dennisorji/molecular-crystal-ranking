# Research artifact inventory

The repository contains seven computational notebooks, six manuscript figures, 23 selected result records (21 original files and two aggregate extracts), figure-rendering code, and source and integrity manifests.

| Research area | Available in this repository | Not included |
|---|---|---|
| Source provenance | OMC25 source metadata and Notebook 01 initial CPU environment in [manifests/](manifests/) | Raw OMC25 archive and shard |
| Benchmark construction | Notebook 01 readiness and training baseline summaries | Full structural census, split manifests and feature tables |
| Frozen internal evaluation | Notebook 02 aggregate evaluation and candidate-pool subgroup extract | Per-group evaluations and query plans |
| Sequential acquisition | Notebook 04 four-policy comparison | Full acquisition histories and failure records |
| Decision value | Notebook 05 closure, sequential checkpoint, training accounting and immediate-discovery extract | Full per-group evaluations and regression pilot outputs |
| MLIP analysis | Notebook 06 matched comparison, risk evaluation and allocation bootstrap | Full predictions and model checkpoints |
| Periodic DFT | Notebook 03 four SCF reports, two paired energy comparisons and VASP–QE settings comparison | Raw input/output files, crystal geometries and pseudopotentials |
| External structural diagnostics | Notebook 07 closure and three Cambridge XXXI/XXXII energy and force records | Cambridge source archive, full structure inventory and additional diagnostics |
| Figures | Six PNGs, two historical provenance manifests, source aggregates and verified rendering workflow | Additional historical manuscript-building files |
| Publication | [ChemRxiv preprint and supporting information](https://doi.org/10.26434/chemrxiv.15013732/v1) (external link) | Manuscript and supporting-information PDFs are hosted separately from the repository |

## Integrity and availability

- [Notebook checksums](NOTEBOOK_SHA256SUMS.txt)
- [Result index](results/README.md) and [checksums](results/SHA256SUMS.txt)
- [Figure provenance](FIGURE_PROVENANCE.md) and [checksums](figures/SHA256SUMS.txt)
- [Rendering instructions](scripts/README.md) and [verification report](scripts/render_test_2026-12-08.json)

The available records support inspection of the reported results and reproduction of the six figures from saved aggregates. A complete computational rerun requires additional source data, calculation files and intermediate artifacts. See [data availability](DATA_AVAILABILITY.md) and [reproducibility](REPRODUCIBILITY.md).
