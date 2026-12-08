# Research artifact inventory

## Public repository contents

The current GitHub repository contains:

- Seven cleaned Jupyter notebooks under `notebooks/`
- The notebook SHA-256 manifest
- Six original manuscript PNGs, both figure provenance manifests, and figure SHA-256 checksums under [`figures/`](figures/)
- 23 selected result records (21 originals and two documented aggregate extracts) with an index and SHA-256 checksums under [`results/`](results/)
- Original v0.2 figure script, portable renderer for all six figures, plotting dependencies and successful recorded render test under [`scripts/`](scripts/)
- Project overview, reproducibility, data-availability, citation, and license documentation

The repository does **not** currently contain the raw OMC25 or Cambridge archives, the full set of derived CSV/JSON result files, pretrained model weights, pseudopotentials, DFT calculation directories, or the manuscript and supporting-information files.

## Private working archive

The research workflow retains supporting artifacts in the private Google Drive project archive. The following inventory describes artifact families and their current release status; it does not make those files publicly downloadable.

| Area | Retained artifact families | Public-repository status |
|---|---|---|
| Source and provenance | OMC25 source metadata, archive/shard manifests, environment snapshot | OMC25 source metadata and the Notebook 01 initial CPU-runtime snapshot are committed under `manifests/`; raw archive and shard are not included |
| Benchmark construction | Candidate/group inventories, split manifests, feature tables, structural and chemistry audits | Benchmark readiness and Notebook 01 closure summaries committed; full split and feature tables remain private |
| Frozen evaluation | Baseline comparisons, pairwise-ranking evaluations, query plans, evaluation summaries, bootstrap and robustness records | Historical test aggregate summary and Figure 6 subgroup extract committed; other files remain private |
| Sequential acquisition | Notebook 04 policy evaluations, query histories, failure characterization, and checkpoints | Four-policy aggregate CSV committed; other files remain private |
| Decision-value analysis | Notebook 05 acquisition comparisons, energy-regression pilots, and scientific-closure records | Scientific closure, sequential checkpoint, training accounting and Figure 5 extract committed; full per-group tables remain private |
| MLIP analysis | Notebook 06 MACE predictions, risk analyses, model manifests, and decision-value records | Matched comparison, risk evaluation and second-query bootstrap aggregates committed; other results and model checkpoints not included |
| External structural diagnostics | Notebook 07 Cambridge XXXI/XXXII archive inventory, structural audit, prediction batches, force/stress diagnostics, and case-study records | Scientific closure and three selected XXXI/XXXII energy/force diagnostics committed; other records and external archive are not included |
| Atomistic validation | JAGFOM source-verified EXTXYZ structures, export manifests, QE inputs/outputs, pseudopotential records, and cutoff/k-point checks | Four original SCF summaries, two paired comparisons and settings audit committed; raw input/output files, structures and pseudopotentials not included |
| Publication figures | Six manuscript figure PNGs and two original machine-readable figure-provenance JSON records | Committed in [`figures/`](figures/); all six PNGs match the recovered archived originals |
| Publication materials | Manuscript draft and supporting information | Retained separately in the private working archive; not included in this repository |

## Figures and supplementary information

The six original manuscript PNGs and the unchanged v0.2 and v0.4 provenance JSON records are committed under [`figures/`](figures/). Their Git blob identifiers match those independently computed from the recovered archive; the corresponding SHA-256 digests are in [`figures/SHA256SUMS.txt`](figures/SHA256SUMS.txt). Their source-to-figure map is documented in [`FIGURE_PROVENANCE.md`](FIGURE_PROVENANCE.md). The four original source files for Figures 1–4 are committed and hash-matched to the figure provenance; Figures 5–6 have explicitly labeled extracts from saved notebook outputs. Remaining source tables require separate curation and permission checks; reconcile every value and caption against the final manuscript before release.

The supporting-information document and manuscript working files remain separate from this public repository. They should be synchronized with the final figure numbering, table numbering, references, and claim limitations before a preprint release.

## Redistribution and licensing

- Raw source archives and third-party structural data are governed by their original providers' terms.
- Pretrained MACE model weights and pseudopotentials retain their own licenses and redistribution conditions.
- The repository MIT license applies to original repository software and documentation only; it does not override third-party terms.
- Derived tables and structural exports must be checked for source-data redistribution restrictions before upload.

## Release status

No permanent public data archive or preprint DOI is assigned in this inventory. The 23 selected records are publicly available in GitHub; other unlisted derived results remain private. Full redistribution clearance and immutable archival release are not yet established.

## Next release actions

1. Confirm redistribution permissions for each proposed derived artifact.
2. Select a minimal, scientifically sufficient set of benchmark, evaluation, atomistic-validation, and external-diagnostic files.
3. Reconcile the preserved publication figures with the permitted source tables and final manuscript; no regeneration is required merely to organize the repository.
4. Add the permitted files with checksums and update this inventory.
5. Update the manuscript and data-availability statement only after the public archive and persistent identifier exist.
