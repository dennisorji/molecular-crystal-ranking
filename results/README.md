# Research results

This directory contains 21 original research records and two aggregate extracts from saved notebook outputs. The source files for Figures 1–4 match their original [provenance hashes](../figures/figure_provenance_v0_2.json).

## Original result records

| Notebook | File | Analysis |
|---|---|---|
| 01 | [notebook01_closure_20261028_v0_1.json](notebook_01/notebook01_closure_20261028_v0_1.json) | Training baseline and closure |
| 01 | [provisional_benchmark_readiness_v0_1.json](notebook_01/provisional_benchmark_readiness_v0_1.json) | Benchmark eligibility and limitations |
| 02 | [test_vdw_ranker_evaluation_summary_v0_1.json](notebook_02/test_vdw_ranker_evaluation_summary_v0_1.json) | Historical 49-group frozen test; Figure 1 |
| 03 | [mesh_3x3x3_wfc60_rho600/paired_comparison.json](notebook_03/mesh_3x3x3_wfc60_rho600/paired_comparison.json) | Dense mesh comparison at 60/600 Ry |
| 03 | [mesh_3x3x3_wfc80_rho800/paired_comparison.json](notebook_03/mesh_3x3x3_wfc80_rho800/paired_comparison.json) | Dense mesh cutoff sensitivity at 80/800 Ry |
| 03 | [mesh_3x3x3_wfc60_rho600/row_206946/scf_report.json](notebook_03/mesh_3x3x3_wfc60_rho600/row_206946/scf_report.json) | 60/600 Ry SCF row 206946 |
| 03 | [mesh_3x3x3_wfc60_rho600/row_274568/scf_report.json](notebook_03/mesh_3x3x3_wfc60_rho600/row_274568/scf_report.json) | 60/600 Ry SCF row 274568 |
| 03 | [mesh_3x3x3_wfc80_rho800/row_206946/scf_report.json](notebook_03/mesh_3x3x3_wfc80_rho800/row_206946/scf_report.json) | 80/800 Ry SCF row 206946 |
| 03 | [mesh_3x3x3_wfc80_rho800/row_274568/scf_report.json](notebook_03/mesh_3x3x3_wfc80_rho800/row_274568/scf_report.json) | 80/800 Ry SCF row 274568 |
| 03 | [omc25_qe_settings_comparison_v0_1.json](notebook_03/omc25_qe_settings_comparison_v0_1.json) | Method settings and historical k-point uncertainty |
| 04 | [policy_summary_v0_1.csv](notebook_04/policy_summary_v0_1.csv) | Four policies on 192 development groups; Figure 2 |
| 05 | [scientific_closure_v0_1.json](notebook_05/scientific_closure_v0_1.json) | Decision-value analysis summary |
| 05 | [sequential_checkpoint_manifest_v0_1.json](notebook_05/sequential_checkpoint_manifest_v0_1.json) | Sequential-learning results |
| 05 | [training_accounting_v0_1.csv](notebook_05/training_accounting_v0_1.csv) | Matched training-label accounting |
| 06 | [matched_classical_mlip_full_v0_1.json](notebook_06/matched_classical_mlip_full_v0_1.json) | Matched 236-group development comparison; Figure 3 |
| 06 | [second_query_allocation_bootstrap_v0_1.json](notebook_06/second_query_allocation_bootstrap_v0_1.json) | Decision-value bootstrap; Figure 4 |
| 06 | [validation_risk_evaluation_v0_1.json](notebook_06/validation_risk_evaluation_v0_1.json) | Previously inspected 56-group validation risk assessment |
| 07 | [scientific_closure_v0_1.json](notebook_07/scientific_closure_v0_1.json) | Physical-reliability findings and limitations |
| 07 | [cambridge_XXXII_force_diagnostic_v0_1/fixed_seed_forces_v0_1.json](notebook_07/cambridge_XXXII_force_diagnostic_v0_1/fixed_seed_forces_v0_1.json) | XXXII residual force summaries |
| 07 | [cambridge_XXXII_seed_comparison_v0_1/three_model_fixed_seed_comparison_v0_1.json](notebook_07/cambridge_XXXII_seed_comparison_v0_1/three_model_fixed_seed_comparison_v0_1.json) | XXXII model-dependent energy ordering |
| 07 | [cambridge_XXXI_D3BJ_ranking_v0_1/mp0_d3bj_ranking_v0_1.json](notebook_07/cambridge_XXXI_D3BJ_ranking_v0_1/mp0_d3bj_ranking_v0_1.json) | XXXI dispersion-dependent ranking |

## Notebook-output extracts

| File | Source |
|---|---|
| [Figure 5 immediate-discovery results](notebook_05/figure05_immediate_discovery_extract.json) | Notebook 05, cell index 35: frozen Fisher-information and top-two comparison |
| [Figure 6 candidate-pool size results](notebook_02/figure06_group_size_extract.json) | Notebook 02, cell index 55, and v0.4 figure provenance |

Cell indexes are zero-based. The extracts preserve the reported aggregate values and displayed precision; they are not newly calculated experimental results.

## Physical-validation results

The four SCF reports describe electronically converged fixed-geometry calculations on the selected JAGFOM pair at a 3×3×3 k-point mesh. The two paired comparisons report energy gaps of +83.056860623 and +83.041862457 kJ/mol per molecule at 60/600 and 80/800 Ry, respectively (row 206946 minus row 274568, Z = 2). Energy ordering is preserved; exhaustive cutoff and k-point convergence and fully relaxed minima are not established.

The Cambridge XXXI/XXXII records describe potential-dependent energy and residual-force diagnostics. Absolute energies from different model families are not directly comparable. These case studies do not establish an independent equilibrium-energy benchmark.

## Integrity and interpretation

From the repository root:

```sh
(cd results && sha256sum -c SHA256SUMS.txt)
```

The internal test in Notebook 02 has already been evaluated. Subsequent development analyses do not constitute independent tests, and results from different populations should not be pooled. Retrospective energy-label query counts do not establish prospective computational savings.

See [DATA_AVAILABILITY.md](../DATA_AVAILABILITY.md) for the scope of the distributed records.
