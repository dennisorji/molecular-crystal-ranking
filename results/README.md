# Selected aggregate research results

This directory contains six original, unmodified CSV/JSON files retrieved from the historical project archive. The four figure-source files for Figures 1–4 match the SHA-256 values in the original [figure provenance record](../figures/figure_provenance_v0_2.json). The other two files are preserved aggregate evaluation/closure records whose hashes were computed directly from their source bytes; no prior independent digest match is asserted for them.

| Notebook | Original result file | Scope |
|---|---|---|
| 02 | [test_vdw_ranker_evaluation_summary_v0_1.json](notebook_02/test_vdw_ranker_evaluation_summary_v0_1.json) | Historical 49-group frozen test; Figure 1 |
| 04 | [policy_summary_v0_1.csv](notebook_04/policy_summary_v0_1.csv) | Four policies on 192 development groups; Figure 2 |
| 05 | [scientific_closure_v0_1.json](notebook_05/scientific_closure_v0_1.json) | Exploratory closure; not the complete Figure 5 source |
| 06 | [matched_classical_mlip_full_v0_1.json](notebook_06/matched_classical_mlip_full_v0_1.json) | Matched 236-group development comparison; Figure 3 |
| 06 | [second_query_allocation_bootstrap_v0_1.json](notebook_06/second_query_allocation_bootstrap_v0_1.json) | Decision-value bootstrap; Figure 4 |
| 06 | [validation_risk_evaluation_v0_1.json](notebook_06/validation_risk_evaluation_v0_1.json) | Previously inspected 56-group validation risk assessment |

## Integrity

From the repository root:

```sh
(cd results && sha256sum -c SHA256SUMS.txt)
```

The original files retain their historical terminology and status flags. The Notebook 02 test is historical and has already been inspected; later development analyses do not constitute independent tests. Group counts and evaluation populations differ between notebooks. The records describe retrospective energy-label selection, not demonstrated prospective DFT savings or validated equilibrium polymorph prediction.

Only aggregate author-generated statistics and closure metadata are included in this stage. No individual source geometries, crystal-level reference labels, raw archives, weights or pseudopotentials are included. Broader third-party redistribution permissions and a full fresh-environment reproduction remain unresolved. Figures 5 and 6 are traced to historical notebook outputs and their preserved v0.4 provenance record; the closure JSON is not a substitute for the executed Fisher-information comparison. Notebook 01, 03 and 07 result packages have not yet been curated.
