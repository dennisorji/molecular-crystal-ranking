# Manuscript figures

The six PNGs are the original manuscript figures. The figure-source relationships, evaluation populations and interpretation limits are documented in [FIGURE_PROVENANCE.md](../FIGURE_PROVENANCE.md).

| Figure | File | Source |
|---|---|---|
| 1 | [Historical internal test](Fig01_notebook02_historical_discovery.png) | [Notebook 02 evaluation](../results/notebook_02/test_vdw_ranker_evaluation_summary_v0_1.json) |
| 2 | [Acquisition policies](Fig02_notebook04_acquisition_policies.png) | [Notebook 04 policy comparison](../results/notebook_04/policy_summary_v0_1.csv) |
| 3 | [Pretrained MLIP and classical ranking](Fig03_notebook06_model_discovery.png) | [Notebook 06 matched comparison](../results/notebook_06/matched_classical_mlip_full_v0_1.json) |
| 4 | [Second-query allocation uncertainty](Fig04_notebook06_decision_value_uncertainty.png) | [Notebook 06 bootstrap](../results/notebook_06/second_query_allocation_bootstrap_v0_1.json) |
| 5 | [Fisher information and selection regret](Fig05_notebook05_information_vs_regret.png) | [Notebook 05 immediate-discovery extract](../results/notebook_05/figure05_immediate_discovery_extract.json) |
| 6 | [Candidate-pool size and discovery](Fig06_notebook02_two_query_group_heterogeneity.png) | [Notebook 02 subgroup extract](../results/notebook_02/figure06_group_size_extract.json) |

## Provenance and verification

- [v0.2 provenance](figure_provenance_v0_2.json): Figures 1–4.
- [v0.4 provenance](figure_provenance_v0_4.json): Figures 5–6.
- [SHA-256 checksums](SHA256SUMS.txt): original PNGs and provenance manifests.

The PNG hashes match the original provenance records. All six figures were reproduced from saved aggregates with exact SHA-256 matches in the [rendering verification test](../scripts/render_test_2026-12-08.json). See [rendering instructions](../scripts/README.md).

The figures describe distinct retrospective evaluation populations and should not be pooled. They do not establish thermodynamic polymorph stability or prospective DFT cost savings.
