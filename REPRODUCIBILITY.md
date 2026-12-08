# Reproducibility

## Status

The seven notebooks are historical computational records, not a clean, self-contained pipeline. Saved outputs and failed attempts are retained. A complete rerun from a fresh environment has not been established.

## Execution order

1. Read Notebook 01 for source acquisition, provenance, screening and partition construction.
2. Read Notebook 02 for feature generation, model fitting and the frozen internal test.
3. Read Notebook 03 for source-verified JAGFOM structures and independent fixed-geometry DFT.
4. Read Notebooks 04 and 05 for restricted-oracle sequential acquisition and decision-value experiments.
5. Read Notebook 06 for pretrained MACE inference and risk analysis.
6. Read Notebook 07 for external Cambridge structural diagnostics.

## Environment

The original workflow used Google Colab, Python, NumPy, pandas, scikit-learn, ASE, pymatgen, OXtalign and ASE database backends. Specific installation commands and version checks are recorded in the notebooks. Notebook 03 uses a source-built CPU Quantum ESPRESSO 7.6 executable and verified SSSP 1.3.0 PBE Efficiency pseudopotentials; Notebook 06 records the MACE model configurations and numerical precision. GPU-dependent inference steps require a suitable PyTorch/CUDA environment. A single pinned environment covering every historical runtime has not yet been reconstructed.

## Paths and integrity

Historical paths under /content/drive/MyDrive/JCTC_Polymorph_Project/polymorph-al and temporary Colab paths are retained as originally executed. These are historical project identifiers, not journal submission claims. Recreate the expected directory layout or adapt a separate working copy. Never change the original split salt, frozen decisions, source row identifiers or reference labels.

Check archive and artifact fingerprints against the saved manifests before computation. Do not run all cells indiscriminately: some intentionally refuse to overwrite existing artifacts, and some require separate runtime setups or large downloads. Use a separate scratch workspace for reproduction attempts. Preserve original outputs and the historical test partition; do not use that partition to select new models.

## Aggregate result verification

The selected original results are indexed in [`results/README.md`](results/README.md). Run `(cd results && sha256sum -c SHA256SUMS.txt)` from the repository root to check file integrity. The four source files for Figures 1–4 match the original figure-provenance hashes. The selected DFT and Cambridge summaries preserve the recorded settings, hashes and scientific limitations. The two new figure-source extracts cite exact notebook snapshot hashes and zero-based cell indexes. This checks recorded bytes, not independent recalculation or a new test.

## Figure rendering reproduction

Use the tested plotting-only entry point in [`scripts/`](scripts/): install `scripts/requirements-figures.txt` in an isolated environment and run `python scripts/reproduce_figures.py --output-dir build/regenerated_figures`. The [actual recorded test](scripts/render_test_2026-12-08.json) reproduced all six archived PNG SHA-256 values. The renderer consumes the saved aggregates, checks their historical provenance and writes only to a new output directory. The underlying computational experiments have not been independently rerun.

## Missing prerequisites

Raw source archives, intermediate tables, checkpoints, model weights and DFT logs may be required. See DATA_AVAILABILITY.md. The presence of notebooks does not by itself establish full computational reproducibility. A manifest of redistributable artifacts and an independently tested execution procedure are still needed.
