# Data and artifact availability

## External data

- OMC25: source of periodic molecular-crystal configurations and recorded DFT reference energies. Notebook 01 records acquisition and screening; the historical analysis used the verified archive member train/data0003.aselmdb.
- Cambridge Seventh Crystal Structure Prediction Blind Test supplementary archive: the SI-C structural candidate archive is documented in Notebook 07. It is used for external structural case studies, not a comprehensive reference-energy benchmark.
- SSSP PBE Efficiency 1.3.0 pseudopotentials and pretrained MACE-OFF23 Small / MACE-MP-0 Small models: obtain from their original providers, using the model and file fingerprints recorded in the notebooks.

## Redistribution

Third-party archives, model weights, pseudopotentials and structural data are not automatically covered by the repository MIT license. Consult the original source terms before redistributing any of them. The repository will initially contain original analysis code and permitted computational records; raw datasets are not included.

## Publication figures

The six original rendered manuscript figures and both historical figure provenance JSON files are available in [`figures/`](figures/). See [`figures/SHA256SUMS.txt`](figures/SHA256SUMS.txt) for their byte-integrity checksums. Underlying figure source tables and other derived artifacts are not yet fully released.

## Derived artifacts

23 selected author-generated research records (21 original files and two labeled notebook-output extracts) are available in [`results/`](results/) with a [source index](results/README.md) and [SHA-256 manifest](results/SHA256SUMS.txt). These include the original four figure-source tables for Figures 1–4, aggregate extracts for Figures 5–6, benchmark closure, selected independent DFT report summaries and Cambridge model-prediction diagnostics. No raw third-party crystal structures, reference-energy tables, weights or pseudopotentials were added. Remaining partition manifests, feature tables, query histories, model records and raw DFT inputs/outputs require separate curation and redistribution checks. Full reproduction completeness is not yet established. Do not treat a listed artifact as downloadable until it appears in the repository or a linked archive.

No preprint DOI or permanent data archive has been assigned in this documentation.


## Artifact inventory and environment

The repository's [`ARTIFACT_INVENTORY.md`](ARTIFACT_INVENTORY.md) distinguishes files committed here from derived results retained in the private working archive and identifies the remaining release checks. Notebook-specific recorded environments are documented in [`ENVIRONMENT.md`](ENVIRONMENT.md). These documents do not imply that private working files are publicly accessible or that a clean end-to-end rerun has been completed.
