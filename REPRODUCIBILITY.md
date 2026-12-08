# Reproducibility

## Computational workflow

The [seven notebooks](notebooks/) document the original analyses and preserve their outputs. The workflow comprises source acquisition and benchmark construction (01), geometry-based ranking (02), fixed-geometry DFT (03), sequential acquisition and decision-value analysis (04–05), pretrained MACE inference and risk assessment (06), and Cambridge structural diagnostics (07).

The original analyses used several Google Colab runtimes. See [ENVIRONMENT.md](ENVIRONMENT.md) for recorded versions, CPU Quantum ESPRESSO settings and GPU inference requirements. A single environment for the complete workflow has not been validated.

## Figure reproduction

From the repository root, with Python 3.13.5 in an isolated environment:

```sh
python -m pip install -r scripts/requirements-figures.txt
python scripts/reproduce_figures.py --output-dir build/regenerated_figures
```

The renderer verifies its inputs, uses saved aggregate results and writes to a new directory. The [verification report](scripts/render_test_2026-12-08.json) records exact SHA-256 matches for all six figures. See [scripts/README.md](scripts/README.md) for details.

## Integrity verification

From the repository root on a system with `sha256sum`:

```sh
sha256sum -c NOTEBOOK_SHA256SUMS.txt
(cd figures && sha256sum -c SHA256SUMS.txt)
(cd results && sha256sum -c SHA256SUMS.txt)
(cd scripts && sha256sum -c SHA256SUMS.txt)
```

## Computational requirements and limitations

Historical absolute paths are retained in the notebooks and source records. Reconstruct the required directory layout or adapt a separate working copy. Some notebook cells depend on existing artifacts, external source files or large downloads. Preserve the original split definitions, committed query decisions, source identifiers and reference labels. The previously evaluated internal test is not suitable for selecting new models.

The available files support result inspection and figure rendering. Full independent reproduction of the computational experiments has not been established. Additional raw source data, intermediate tables, model checkpoints and DFT inputs and outputs may be needed; see [DATA_AVAILABILITY.md](DATA_AVAILABILITY.md) and [ARTIFACT_INVENTORY.md](ARTIFACT_INVENTORY.md).
