# Figure provenance map

## Scope

This map records the source-to-figure relationships documented in the working manuscript and Supporting Information. It is a provenance guide, not an independent reproduction of the figures. The six original manuscript PNGs and both historical machine-readable provenance JSON records are committed under [`figures/`](figures/). Their Git blob identifiers match those computed from the recovered archived originals. This is byte-integrity verification, not a new scientific experiment.

## Main-text figures

| Figure | Frozen PNG filename | SHA-256 prefix in the audit report | Scientific content | Source of record | Interpretation boundary |
|---|---|---|---|---|---|
| 1 | [Fig01_notebook02_historical_discovery.png](figures/Fig01_notebook02_historical_discovery.png) | `4870824d67247dff03` | One- and two-query minimum-discovery performance on the 49-group historical frozen test | Notebook 02 and the [frozen-test evaluation summary](results/notebook_02/test_vdw_ranker_evaluation_summary_v0_1.json) | The historical test has been inspected; it cannot validate later methods independently |
| 2 | [Fig02_notebook04_acquisition_policies.png](figures/Fig02_notebook04_acquisition_policies.png) | `803c156ea6895bcf49` | Four-policy comparison at two retrospective queries per group on 192 development groups | Notebook 04 executed cells 12, 16, 18, 22, 24–26, 56, 58–60 and 64; [saved policy-summary CSV](results/notebook_04/policy_summary_v0_1.csv) | Exploratory development comparison, not independent confirmation |
| 3 | [Fig03_notebook06_model_discovery.png](figures/Fig03_notebook06_model_discovery.png) | `f4728d9ae7b95b7378` | One- and two-query minimum-discovery performance for two pretrained MACE potentials and two classical selectors on the 236-group Notebook 06 development cohort | Notebook 06 [matched classical/MLIP comparison JSON](results/notebook_06/matched_classical_mlip_full_v0_1.json) and associated saved model records | Does not demonstrate prospective DFT-relaxation savings |
| 4 | [Fig04_notebook06_decision_value_uncertainty.png](figures/Fig04_notebook06_decision_value_uncertainty.png) | `105e6e3419182f8f1f` | Paired bootstrap comparison of combined margin–disagreement risk against margin-only second-query allocation | Notebook 06 [validation-risk evaluation](results/notebook_06/validation_risk_evaluation_v0_1.json) and [second-query allocation bootstrap JSON](results/notebook_06/second_query_allocation_bootstrap_v0_1.json); scientific decision checkpoint | The reported intervals include zero for both the 236-group training out-of-fold analysis and the 56-group previously inspected validation evaluation |
| 5 | [Fig05_notebook05_information_vs_regret.png](figures/Fig05_notebook05_information_vs_regret.png) | `8ecfb67506b96792e0` | Seed-trained Fisher-information selection versus frozen top-two on the 192-group inspected development population | Notebook 05 executed cell 35; [aggregate extract](results/notebook_05/figure05_immediate_discovery_extract.json); sequential checkpoint manifest and [scientific-closure record](results/notebook_05/scientific_closure_v0_1.json) | Exploratory comparison, not independent validation |
| 6 | [Fig06_notebook02_two_query_group_heterogeneity.png](figures/Fig06_notebook02_two_query_group_heterogeneity.png) | `a3ab2990d0d26e55c3` | Two-query minimum-discovery performance by candidate-set size on the 49-group historical frozen test | Notebook 02 executed cell 55 and [aggregate subgroup extract](results/notebook_02/figure06_group_size_extract.json) | Descriptive subgroup view of an already inspected historical test |

The audit report records the SHA-256 prefixes shown above. Full digests are preserved in the original provenance records and listed in [`figures/SHA256SUMS.txt`](figures/SHA256SUMS.txt).

## Atomistic-validation values used in the manuscript

The fixed-geometry JAGFOM PBE-D3 calculations and the 3×3×3 cutoff comparison are sourced to Notebook 03 executed cells 138, 141–143 and 163, together with the [60/600 Ry paired report](results/notebook_03/mesh_3x3x3_wfc60_rho600/paired_comparison.json) and [80/800 Ry paired report](results/notebook_03/mesh_3x3x3_wfc80_rho800/paired_comparison.json). The four corresponding SCF summaries are indexed under `results/`. They must retain the manuscript's limitations: the calculations compare two selected fixed geometries, preserve their qualitative ordering, and do not establish exhaustive cutoff/k-point convergence, full structural relaxation, or general polymorph-energy accuracy.

## Provenance records and release status

The working Supporting Information identifies the machine-readable figure provenance record as:

`Polymorph_Preprint_Figures_v0_4/figure_provenance_v0_4.json`

It also records an earlier figure-provenance directory under `Polymorph_Preprint_Figures_v0_2`. The original records are now available at [`figures/figure_provenance_v0_2.json`](figures/figure_provenance_v0_2.json) (Figures 1–4) and [`figures/figure_provenance_v0_4.json`](figures/figure_provenance_v0_4.json) (Figures 5–6). Historical paths inside those records are retained unchanged.

The four original source files named in the v0.2 provenance manifest are now present under `results/`, and their full SHA-256 digests match that manifest. Figures 5 and 6 remain traced to the original executed notebook outputs and the v0.4 manifest; the new aggregate extracts are explicitly labeled and preserve the displayed precision. Historical source hashes are not altered.

The [portable renderer](scripts/reproduce_figures.py) and [archived v0.2 source](scripts/archive/build_preprint_figures_v0_2.py) are committed. The [8 December rendering test](scripts/render_test_2026-12-08.json) matched all six original PNG SHA-256 hashes from saved aggregate sources. The original v0.4 combined manuscript builder remains in the historical archives; the portable renderer adapts only its plotting logic.

Remaining checks before preprint release:

1. Verify remaining underlying source records against the cited notebook outputs, without changing the historical test or refitting models.
2. Confirm all numerical values, units, normalizations, sample counts and captions against the final manuscript.
3. Curate and commit permitted source tables with checksums, then update this map and the artifact inventory.

The figure descriptions and limitations above follow the working manuscript/SI. Final figure numbering or captions must be synchronized if the manuscript changes.
