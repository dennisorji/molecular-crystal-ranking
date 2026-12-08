# Selected aggregate research results

This directory contains 21 original, unmodified CSV/JSON research records retrieved from the historical project archive and two explicitly labeled aggregate extracts from preserved notebook outputs. The four figure-source files for Figures 1–4 match the SHA-256 values in the original [figure provenance record](../figures/figure_provenance_v0_2.json). The other original files are selected author-generated benchmark, acquisition, fixed-geometry DFT and physical-reliability records. Historical cross-record hashes were checked where available; new release hashes were computed from source bytes.

| Notebook | Original result file | Scope |
|---|---|---|
| 02 | [test_vdw_ranker_evaluation_summary_v0_1.json](notebook_02/test_vdw_ranker_evaluation_summary_v0_1.json) | Historical 49-group frozen test; Figure 1 |
| 04 | [policy_summary_v0_1.csv](notebook_04/policy_summary_v0_1.csv) | Four policies on 192 development groups; Figure 2 |
| 05 | [scientific_closure_v0_1.json](notebook_05/scientific_closure_v0_1.json) | Exploratory closure; not the complete Figure 5 source |
| 06 | [matched_classical_mlip_full_v0_1.json](notebook_06/matched_classical_mlip_full_v0_1.json) | Matched 236-group development comparison; Figure 3 |
| 06 | [second_query_allocation_bootstrap_v0_1.json](notebook_06/second_query_allocation_bootstrap_v0_1.json) | Decision-value bootstrap; Figure 4 |
| 06 | [validation_risk_evaluation_v0_1.json](notebook_06/validation_risk_evaluation_v0_1.json) | Previously inspected 56-group validation risk assessment |


| 01 | [notebook01_closure_20261028_v0_1.json](notebook_01/notebook01_closure_20261028_v0_1.json) | Training baseline and closure |
| 01 | [provisional_benchmark_readiness_v0_1.json](notebook_01/provisional_benchmark_readiness_v0_1.json) | Benchmark eligibility and limitations |
| 03 | [mesh_3x3x3_wfc60_rho600/paired_comparison.json](notebook_03/mesh_3x3x3_wfc60_rho600/paired_comparison.json) | Dense mesh comparison at 60/600 Ry |
| 03 | [mesh_3x3x3_wfc80_rho800/paired_comparison.json](notebook_03/mesh_3x3x3_wfc80_rho800/paired_comparison.json) | Dense mesh cutoff sensitivity at 80/800 Ry |
| 03 | [mesh_3x3x3_wfc60_rho600/row_206946/scf_report.json](notebook_03/mesh_3x3x3_wfc60_rho600/row_206946/scf_report.json) | 60/600 Ry SCF row 206946 |
| 03 | [mesh_3x3x3_wfc60_rho600/row_274568/scf_report.json](notebook_03/mesh_3x3x3_wfc60_rho600/row_274568/scf_report.json) | 60/600 Ry SCF row 274568 |
| 03 | [mesh_3x3x3_wfc80_rho800/row_206946/scf_report.json](notebook_03/mesh_3x3x3_wfc80_rho800/row_206946/scf_report.json) | 80/800 Ry SCF row 206946 |
| 03 | [mesh_3x3x3_wfc80_rho800/row_274568/scf_report.json](notebook_03/mesh_3x3x3_wfc80_rho800/row_274568/scf_report.json) | 80/800 Ry SCF row 274568 |
| 03 | [omc25_qe_settings_comparison_v0_1.json](notebook_03/omc25_qe_settings_comparison_v0_1.json) | Method settings and historical k-point uncertainty |
| 05 | [sequential_checkpoint_manifest_v0_1.json](notebook_05/sequential_checkpoint_manifest_v0_1.json) | Sequential-learning closure, distinct from immediate-discovery comparison |
| 05 | [training_accounting_v0_1.csv](notebook_05/training_accounting_v0_1.csv) | Matched training-label accounting |
| 07 | [scientific_closure_v0_1.json](notebook_07/scientific_closure_v0_1.json) | Physical-reliability closure and limits |
| 07 | [cambridge_XXXII_force_diagnostic_v0_1/fixed_seed_forces_v0_1.json](notebook_07/cambridge_XXXII_force_diagnostic_v0_1/fixed_seed_forces_v0_1.json) | XXXII residual force summaries |
| 07 | [cambridge_XXXII_seed_comparison_v0_1/three_model_fixed_seed_comparison_v0_1.json](notebook_07/cambridge_XXXII_seed_comparison_v0_1/three_model_fixed_seed_comparison_v0_1.json) | XXXII model-dependent energy ordering |
| 07 | [cambridge_XXXI_D3BJ_ranking_v0_1/mp0_d3bj_ranking_v0_1.json](notebook_07/cambridge_XXXI_D3BJ_ranking_v0_1/mp0_d3bj_ranking_v0_1.json) | XXXI dispersion-dependent ranking |

## Aggregate extracts (created for repository packaging)

- [Figure 5 immediate discovery](notebook_05/figure05_immediate_discovery_extract.json): Notebook 05 zero-based cell 35, with the reported bootstrap interval and displayed numerical precision. This is distinct from the sequential-learning checkpoint.
- [Figure 6 group-size results](notebook_02/figure06_group_size_extract.json): Notebook 02 zero-based cell 55, with exact group counts from the original v0.4 figure provenance and displayed mean regrets.

Neither extract is an original exported result file or a fresh calculation. Both identify the committed notebook snapshot and its SHA-256.

## Physical-validation scope

The selected QE reports preserve four electronically converged fixed-geometry SCF calculations at a 3×3×3 mesh (60/600 and 80/800 Ry), the two original paired comparisons and a settings comparison. The recorded gaps are +83.056860623 and +83.041862457 kJ/mol per molecule (row 206946 minus row 274568, Z=2). The ordering is unchanged, but exhaustive cutoff/k-point convergence and relaxed minima are not established. Historical absolute paths and status flags are retained. The Cambridge files record author-generated energy/force summaries, not raw CIFs or an independently validated equilibrium-energy benchmark; absolute energies from different model families should not be compared directly.

## Integrity

From the repository root:

```sh
(cd results && sha256sum -c SHA256SUMS.txt)
```

The original files retain their historical terminology and status flags. The Notebook 02 test is historical and has already been inspected; later development analyses do not constitute independent tests. Group counts and evaluation populations differ between notebooks. The records describe retrospective energy-label selection, not demonstrated prospective DFT savings or validated equilibrium polymorph prediction.

This selected set contains author-generated aggregate statistics, closure metadata, and selected independent calculation and model-prediction reports. No raw crystal geometries, source reference-energy tables, raw archives, model weights or pseudopotentials were added. Remaining data redistribution permissions, full intermediate artifacts, raw QE logs and inputs, full external case-study records, and a fresh-environment reproduction remain unresolved.
