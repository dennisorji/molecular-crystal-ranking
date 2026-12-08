# Figure-generation and rendering verification

This package reproduces the six historical manuscript PNGs using only the committed, verified saved aggregate data and provenance records. It does not run notebooks, train models, calculate new energies or modify the original images.

## Quick start

From the repository root, use Python 3.13.5 (the tested interpreter) and an isolated environment.

```sh
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r scripts/requirements-figures.txt
python scripts/reproduce_figures.py --output-dir build/regenerated_figures
```

The output directory must be new; the script refuses to overwrite protected repository directories. It verifies the six original PNGs, the two historical figure-provenance files, the exact original v0.2 script and all six input result records against SHA-256 digests. The scratch runner modifies only the absolute input/output root of the archived v0.2 script. The v0.4 plotting section is adapted to read the committed aggregate extracts and is checked against the original v0.4 provenance. It does not execute the original manuscript-rewriting and packaging steps.

The output contains six new PNGs and a render_report.json showing the old/new checksums and byte-identity status.

## Historical source provenance

| File | Role | SHA-256 of recovered original |
|---|---|---|
| [build_preprint_figures_v0_2.py](archive/build_preprint_figures_v0_2.py) | Exact original script for Figures 1–4, preserved unchanged | 50d643c1e91be756bed0a33659a4382ea0b6b3fea71b803319dd859708754b64 |
| build_preprint_v04.py | Historical combined Figures 5–6 and manuscript-editing/packaging script; retained in original preprint archives, not committed in full because it contains superseded manuscript text | c820eb4ab23d842c8bfd637e3c5328182d17a948323e54813717351c13140231 |
| [reproduce_figures.py](reproduce_figures.py) | Portable, tested rendering entry point for all six figures; newly adapted | beeeecc1934942a536161e618fabc905babb27b524f0476dbb3c4061912670a7 |

Both historical scripts were recovered from the 20 November v0.4 preprint package and checked against the byte-identical copies in the v0.5 submission-audit and 23 November finalization packages. The v0.2 script also matches the copy in the v0.2 archive. The historical script is not intended to be executed directly in the repository.

## Recorded rendering test (8 December 2026)

[Actual render report](render_test_2026-12-08.json): 6/6 regenerated PNGs were byte-identical to the archived PNGs, using Python 3.13.5, NumPy 2.3.5, Matplotlib 3.10.8 and the recorded package versions. The test used a scratch copy assembled from the hash-verified historical result files, archived PNGs/provenance and exact committed aggregate extracts. The Git blob SHA of the published portable script was verified against the locally tested bytes. See [script checksums](SHA256SUMS.txt). The requirements file records the installed plotting dependency versions; it is not a platform-independent full runtime lock. Rendering may differ with fonts, OS or library builds even with identical input data.

This is successful reproduction of the published plot bytes from preserved aggregate data, not independent reproduction of the experiments, model training, reference labels or DFT calculations. Full end-to-end scientific reproducibility remains unestablished.
