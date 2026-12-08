# Molecular-crystal polymorph-ranking figures

This directory contains the six original rendered manuscript figures recovered from the archived `Polymorph_Preprint_v0_4_Package.zip` (20 November 2026). The PNG files have been copied byte-for-byte; they were not regenerated for this recovery package.

## Figure inventory and provenance

| Figure | File | Source |
|---|---|---|
| 1 | `Fig01_notebook02_historical_discovery.png` | Notebook 02; `test_vdw_ranker_evaluation_summary_v0_1.json` |
| 2 | `Fig02_notebook04_acquisition_policies.png` | Notebook 04; `policy_summary_v0_1.csv` |
| 3 | `Fig03_notebook06_model_discovery.png` | Notebook 06; `matched_classical_mlip_full_v0_1.json` |
| 4 | `Fig04_notebook06_decision_value_uncertainty.png` | Notebook 06; `second_query_allocation_bootstrap_v0_1.json` |
| 5 | `Fig05_notebook05_information_vs_regret.png` | Notebook 05, executed cell 35 |
| 6 | `Fig06_notebook02_two_query_group_heterogeneity.png` | Notebook 02, executed cell 55 |

The two JSON files preserve the original v0.2 (Figures 1–4) and v0.4 (Figures 5–6) source/checksum records. Figure 5 records the observed minima, mean regrets, and paired interval from its source output. Figure 6 records the candidate-group strata and the baseline/model success counts.

## Integrity and interpretation

All six PNG SHA-256 digests were independently recomputed and matched (i) the original v0.2/v0.4 figure manifests and (ii) the figure entries in `Source_Integrity_Manifest.json` from the 23 November 2026 manuscript finalization package. The finalization package's alternative filenames refer to byte-identical copies.

These are preserved aggregate research figures, not new experiments or newly estimated statistical tests. Their populations differ and must not be pooled. The figures do not establish thermodynamic polymorph stability, a prospective pre-DFT workflow, or demonstrated DFT cost savings.

The original notebook snapshots and underlying result CSV/JSON files remain separate project artifacts; the manifests record the source filenames and hashes available at figure-generation time.


## Available original source results

The four v0.2 figure-source files are committed in [`../results/`](../results/) and match their original recorded hashes. See the [results index](../results/README.md). Figures 5 and 6 continue to use the historical executed notebook outputs documented in the v0.4 provenance record; the new [Figure 5 extract](../results/notebook_05/figure05_immediate_discovery_extract.json) and [Figure 6 extract](../results/notebook_02/figure06_group_size_extract.json) make the aggregate values accessible without rerunning experiments.

## Rendering verification

See [`scripts/README.md`](../scripts/README.md) for the tested plotting-only workflow. The [8 December 2026 test report](../scripts/render_test_2026-12-08.json) records a 6/6 byte-identical reproduction of these archived PNGs from saved aggregate inputs. The originals remain unchanged.
