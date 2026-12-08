# Decision Reliability in Molecular-Crystal Energy Ranking

Research code and computational records for a study of retrospective molecular-crystal energy ranking, decision-oriented reference-energy acquisition, and the physical reliability of machine-learned interatomic potentials.

**Author:** Dennis Obinna Orji  
**Manuscript status:** Preprint in preparation. No DOI or publication claim is made.

## Scientific questions

- Can geometry-derived packing descriptors improve low-energy candidate selection beyond minimum volume?
- Does sequential acquisition of energy labels improve decisions at matched query budgets?
- Can pretrained interatomic potentials improve ranking, and how sensitive are their predictions to geometry and dispersion treatment?

## Research workflow

| Notebook | Focus |
|---|---|
| 01 | Environment, OMC25 provenance, structural screening, benchmark construction |
| 02 | Geometry representation, pairwise ranking, frozen internal test |
| 03 | Decision-level physical interpretation and independent periodic DFT |
| 04 | Sequential acquisition, adaptive updates, and failure analysis |
| 05 | Decision value, variable budgets, information-based acquisition |
| 06 | MACE-OFF23 / MACE-MP-0 ranking, risk estimation, query allocation |
| 07 | Cambridge seventh CSP blind-test structural case studies and physical reliability |

The seven cleaned notebooks are committed under [`notebooks/`](notebooks/). Their SHA-256 checksums are recorded in [`NOTEBOOK_SHA256SUMS.txt`](NOTEBOOK_SHA256SUMS.txt).

## Key findings

The screened OMC25 benchmark comprises 348 ranking groups and 1,154 candidate configurations. The original frozen internal test (49 groups; 165 candidates) showed improved observed minimum-energy discovery for volume plus normalized van der Waals overlap versus minimum volume alone (71.43% versus 61.22% at one query; 93.88% versus 85.71% at two queries). Only the one-query regret-reduction interval excluded zero among the four reported paired test intervals.

Independent fixed-geometry Quantum ESPRESSO PBE-D3 calculations reproduced the ordering of the selected JAGFOM reference pair, but a residual cross-method energy-gap discrepancy remained. Adaptive and information-based strategies did not establish consistent decision superiority. MACE-OFF23 improved observed ranking in eligible development populations; the Cambridge case studies revealed substantial dependence on potential, geometry preparation, and dispersion treatment.

## Scope and limitations

The benchmark uses stored DFT-derived geometries and recorded reference-energy labels. Query counts are not measured total computational costs. Neither the internal ranking results nor the Cambridge structural case studies certify thermodynamic polymorph stability, comprehensive external energy-ranking accuracy, or prospective DFT savings. Possible MLIP pretraining exposure remains unresolved. Negative and inconclusive results are part of the scientific record.

## Environment and release inventory

Recorded notebook-specific software environments are documented in [`ENVIRONMENT.md`](ENVIRONMENT.md). The location and release status of derived tables, atomistic calculations, model outputs, figures, and supplementary materials are summarized in [`ARTIFACT_INVENTORY.md`](ARTIFACT_INVENTORY.md). The source-to-figure map is documented in [`FIGURE_PROVENANCE.md`](FIGURE_PROVENANCE.md). The verified OMC25 source record and initial runtime snapshot are in [`manifests/`](manifests/).

## Figures

The six original manuscript figures and both historical provenance manifests are available in [`figures/`](figures/). All six PNGs were checked against the recovered archived originals; their bytes are unchanged. See the [figure index](figures/README.md) and [SHA-256 manifest](figures/SHA256SUMS.txt).

## Figure rendering

The original Figures 1–4 plotting script and a portable renderer for all six figures are available in [`scripts/`](scripts/). The 8 December 2026 rendering test reproduced all six archived PNGs byte-for-byte from verified saved result records. See the [instructions](scripts/README.md) and [actual test report](scripts/render_test_2026-12-08.json). This verifies figure rendering only, not full computational reproduction.

## Selected results

Selected result records from all seven notebooks are available under [`results/`](results/): 21 preserved original files and two labeled extracts from the saved outputs for Figures 5–6. They include benchmark readiness, historical evaluation, matched acquisition, independent fixed-geometry QE reports and Cambridge physical-reliability diagnostics. See the [result inventory](results/README.md) and [checksums](results/SHA256SUMS.txt).

## Repository status

The seven cleaned notebooks, their integrity manifest, the six original figures, both figure provenance manifests, and 23 selected result records are committed. The repository is not yet a complete executable reproduction package: additional permitted derived artifacts, remaining source tables, and a tested fresh-environment execution workflow still require separate curation and verification.

- [Notebook index](notebooks/README.md)
- [Reproducibility notes](REPRODUCIBILITY.md)
- [Data and artifact policy](DATA_AVAILABILITY.md)
- [Citation metadata](CITATION.cff)
- [License](LICENSE)

The MIT license applies to original software and associated documentation only. Third-party datasets, model weights, pseudopotentials and other externally sourced material retain their own terms. The manuscript DOI and archived release will be added when available.
