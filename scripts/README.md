# Figure rendering

The rendering workflow reproduces the six manuscript PNGs from saved aggregate results, without executing research notebooks, retraining models or performing new energy calculations.

## Usage

From the repository root, create an isolated environment with Python 3.13.5 (the tested version):

```sh
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r scripts/requirements-figures.txt
python scripts/reproduce_figures.py --output-dir build/regenerated_figures
```

Choose a new output directory. The script checks source records, provenance manifests, original PNGs and the archived plotting script against their SHA-256 hashes. It runs the historical v0.2 plotting code in a temporary directory with an adjusted root path. Figures 5–6 use the v0.4 plotting logic and verified aggregate extracts. No manuscript editing is performed.

The output includes six PNGs and `render_report.json`, with the archived and generated hashes and their comparison.

## Files

| File | Purpose |
|---|---|
| [archive/build_preprint_figures_v0_2.py](archive/build_preprint_figures_v0_2.py) | Original plotting code for Figures 1–4; historical paths retained |
| [reproduce_figures.py](reproduce_figures.py) | Portable renderer for Figures 1–6 |
| [requirements-figures.txt](requirements-figures.txt) | Recorded plotting dependency versions |
| [render_test_2026-12-08.json](render_test_2026-12-08.json) | Rendering verification report |
| [SHA256SUMS.txt](SHA256SUMS.txt) | Script and report checksums |

The original v0.4 combined manuscript and figure builder is retained separately in the historical project archive (SHA-256: `c820eb4ab23d842c8bfd637e3c5328182d17a948323e54813717351c13140231`).

## Verification

The 8 December 2026 rendering test records exact SHA-256 matches for all six manuscript PNGs using Python 3.13.5, NumPy 2.3.5 and Matplotlib 3.10.8. The pinned plotting dependencies describe that environment; font availability, operating system and library builds can affect rendered bytes.

Figure-level reproduction does not establish independent reproduction of model fitting, reference labels or DFT calculations.
