# Figure provenance map

## Scope

This map records the source-to-figure relationships documented in the working manuscript and Supporting Information. It is a provenance guide, not an independent reproduction of the figures. The six manuscript figure PNGs were reported as matching their saved SHA-256 provenance manifests in the Supporting Information; the PNGs and the machine-readable provenance JSON are not yet committed to this repository.

## Main-text figures

| Figure | Frozen PNG filename | SHA-256 prefix in the audit report | Scientific content | Source of record | Interpretation boundary |
|---|---|---|---|
| 1 | One- and two-query minimum-discovery performance on the 49-group historical frozen test | Notebook 02 executed cell 55 and the frozen-test evaluation summary | The historical test has been inspected; it cannot validate later methods independently |
| 2 | Four-policy comparison at two retrospective queries per group on 192 development groups | Notebook 04 executed cells 12, 16, 18, 22, 24–26, 56, 58–60 and 64; saved policy-summary CSV | Exploratory development comparison, not independent confirmation |
| 3 | One- and two-query minimum-discovery performance for two pretrained MACE potentials and two classical selectors on the 236-group Notebook 06 development cohort | Notebook 06 matched classical/MLIP comparison JSON and associated saved model records | Does not demonstrate prospective DFT-relaxation savings |
| 4 | Paired bootstrap comparison of combined margin–disagreement risk against margin-only second-query allocation | Notebook 06 validation-risk evaluation and second-query allocation bootstrap JSON; scientific decision checkpoint | The reported intervals include zero for both the 236-group training out-of-fold analysis and the 56-group previously inspected validation evaluation |
| 5 | Seed-trained Fisher-information selection versus frozen top-two on the 192-group inspected development population | Notebook 05 executed cell 35; sequential checkpoint manifest and scientific-closure record | Exploratory comparison, not independent validation |
| 6 | Two-query minimum-discovery rates by candidate-set size on the 49-group historical frozen test | Notebook 02 executed cell 55 and original frozen-test performance table | Descriptive subgroup view of an already inspected historical test |

## Atomistic-validation values used in the manuscript

The fixed-geometry JAGFOM PBE-D3 calculations and the 3×3×3 cutoff comparison are sourced to Notebook 03 executed cells 138, 141–143 and 163, together with the saved paired-comparison reports. They must retain the manuscript's limitations: the calculations compare two selected fixed geometries, preserve their qualitative ordering, and do not establish exhaustive cutoff/k-point convergence, full structural relaxation, or general polymorph-energy accuracy.

## Provenance records and release status

The working Supporting Information identifies the machine-readable figure provenance record as:

`Polymorph_Preprint_Figures_v0_4/figure_provenance_v0_4.json`

It also records an earlier figure-provenance directory under `Polymorph_Preprint_Figures_v0_2`. The six PNGs and the exact provenance JSON/checksum manifest remain in the private working archive and are not part of this GitHub repository. Do not reconstruct or invent their SHA-256 values from captions or screenshots.

Before public release:

1. Retrieve the exact six PNGs and the matching v0.4 provenance JSON.
2. Verify each PNG hash against that JSON.
3. Verify the figure source tables/JSON against the cited notebook outputs and saved records.
4. Confirm all numerical values, units, normalizations, sample counts and captions against the final manuscript.
5. Commit the PNGs, provenance JSON and any permitted source tables together, then update this map and the artifact inventory.

The figure descriptions and limitations above follow the working manuscript/SI. Final figure numbering or captions must be synchronized if the manuscript changes.
