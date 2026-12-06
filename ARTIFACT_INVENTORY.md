# Research artifact inventory

## Public repository contents

The current GitHub repository contains:

- Seven cleaned Jupyter notebooks under `notebooks/`
- The notebook SHA-256 manifest
- Project overview, reproducibility, data-availability, citation, and license documentation

The repository does **not** currently contain the raw OMC25 or Cambridge archives, the full set of derived CSV/JSON result files, pretrained model weights, pseudopotentials, DFT calculation directories, publication figures, or the manuscript and supporting-information files.

## Private working archive

The research workflow retains supporting artifacts in the private Google Drive project archive. The following inventory describes artifact families and their current release status; it does not make those files publicly downloadable.

| Area | Retained artifact families | Public-repository status |
|---|---|---|
| Source and provenance | OMC25 source metadata, archive/shard manifests, environment snapshot | OMC25 source metadata and the Notebook 01 initial CPU-runtime snapshot are committed under `manifests/`; raw archive and shard are not included |
| Benchmark construction | Candidate/group inventories, split manifests, feature tables, structural and chemistry audits | Derived CSV/JSON files remain in the private working archive |
| Frozen evaluation | Baseline comparisons, pairwise-ranking evaluations, query plans, evaluation summaries, bootstrap and robustness records | Derived CSV/JSON files remain in the private working archive |
| Sequential acquisition | Notebook 04 policy evaluations, query histories, failure characterization, and checkpoints | Results remain in the private working archive |
| Decision-value analysis | Notebook 05 acquisition comparisons, energy-regression pilots, and scientific-closure records | Results remain in the private working archive |
| MLIP analysis | Notebook 06 MACE predictions, risk analyses, model manifests, and decision-value records | Results and model checkpoints are not included |
| External structural diagnostics | Notebook 07 Cambridge XXXI/XXXII archive inventory, structural audit, prediction batches, force/stress diagnostics, and case-study records | Derived records remain in the private working archive; the external archive is not included |
| Atomistic validation | JAGFOM source-verified EXTXYZ structures, export manifests, QE inputs/outputs, pseudopotential records, and cutoff/k-point checks | Calculation files and pseudopotentials are not included |
| Publication figures | Six manuscript figure PNGs and a machine-readable figure-provenance JSON/checksum record | Retained in the private working archive; the Supporting Information reports that all six PNGs match their saved SHA-256 provenance manifests; not yet committed here |
| Publication materials | Manuscript draft and supporting information | Retained separately in the private working archive; not included in this repository |

## Figures and supplementary information

The six manuscript figure PNGs already exist in the private working archive and are reported as SHA-256-verified against their provenance manifests in the working Supporting Information. Their source-to-figure map is documented in [`FIGURE_PROVENANCE.md`](FIGURE_PROVENANCE.md). The PNGs and exact machine-readable provenance JSON are not yet committed to this repository, so there is not yet a public, versioned `figures/` release. Before upload, retrieve the exact files, verify their hashes, and reconcile every value and caption against the final manuscript.

The supporting-information document and manuscript working files remain separate from this public repository. They should be synchronized with the final figure numbering, table numbering, references, and claim limitations before a preprint release.

## Redistribution and licensing

- Raw source archives and third-party structural data are governed by their original providers' terms.
- Pretrained MACE model weights and pseudopotentials retain their own licenses and redistribution conditions.
- The repository MIT license applies to original repository software and documentation only; it does not override third-party terms.
- Derived tables and structural exports must be checked for source-data redistribution restrictions before upload.

## Release status

No permanent public data archive or preprint DOI is assigned in this inventory. Until a permitted artifact set is actually uploaded and independently checked, the derived results should be described as retained in the private working archive, not as publicly available.

## Next release actions

1. Confirm redistribution permissions for each proposed derived artifact.
2. Select a minimal, scientifically sufficient set of benchmark, evaluation, atomistic-validation, and external-diagnostic files.
3. Generate and audit publication figures from those exact saved tables.
4. Add the permitted files with checksums and update this inventory.
5. Update the manuscript and data-availability statement only after the public archive and persistent identifier exist.
