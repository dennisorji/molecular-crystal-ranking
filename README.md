<div align="center">

# Decision Reliability in Molecular-Crystal Energy Ranking

### Evaluating Machine-Learning Potentials, Acquisition Strategies, and Physical Validation

**Dennis Obinna Orji** · [ORCID](https://orcid.org/0009-0009-1674-0883)

Enugu State University of Science and Technology, Enugu, Nigeria

Computational chemistry · Molecular crystals · Materials informatics

[Research findings](#research-findings) · [Notebooks](#computational-workflow) · [Figures](figures/) · [Results](results/) · [Reproduction](#figure-reproduction)

[![ChemRxiv preprint](https://img.shields.io/badge/ChemRxiv-Preprint-blue)](https://doi.org/10.26434/chemrxiv.15013732/v1) [![Software DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24977446.svg)](https://doi.org/10.5281/zenodo.24977446)

[Read the preprint](https://doi.org/10.26434/chemrxiv.15013732/v1) · [Archived software release v1.0.0](https://doi.org/10.5281/zenodo.24977446) · [GitHub release](https://github.com/dennisorji/molecular-crystal-ranking/releases/tag/v1.0.0)

*ChemRxiv · Version 1 · Posted 10 December 2026*

</div>

---

## Research overview

Reliable molecular-crystal energy ranking requires more than accurate individual energy predictions. This study evaluates how geometry-based ranking, machine-learned interatomic potentials (MLIPs), and reference-energy acquisition strategies influence the selection of low-energy crystal candidates. Independent periodic DFT calculations and external crystal structure prediction (CSP) case studies provide physical diagnostics of ranking reliability.

<div align="center">

| Benchmark groups | Candidate configurations | Research notebooks | Manuscript figures |
| :---: | :---: | :---: | :---: |
| **348** | **1,154** | **7** | **6** |

</div>

## Research findings

### Geometry-based ranking and pretrained potentials

<table>
<tr>
<td width="50%" align="center">
<a href="figures/Fig01_notebook02_historical_discovery.png"><img src="figures/Fig01_notebook02_historical_discovery.png" alt="Minimum-energy discovery on the historical internal test" width="100%"></a>
<br><strong>Historical internal test</strong>
<br><sub>49 crystal groups · 165 candidates</sub>
</td>
<td width="50%" align="center">
<a href="figures/Fig03_notebook06_model_discovery.png"><img src="figures/Fig03_notebook06_model_discovery.png" alt="Comparison of pretrained interatomic potentials and classical ranking methods" width="100%"></a>
<br><strong>MLIP and classical ranking</strong>
<br><sub>236 matched development groups</sub>
</td>
</tr>
</table>

On the original frozen internal test, the geometry ranker combines volume and normalized van der Waals overlap:

| Minimum-energy discovery | Minimum volume | Geometry ranker |
|---|---:|---:|
| One reference-energy query | 61.22% | **71.43%** |
| Two reference-energy queries | 85.71% | **93.88%** |

Only the one-query regret-reduction confidence interval excluded zero among the four reported paired intervals. In the matched development comparison, MACE-OFF23 improved observed ranking performance, but its two-query advantage over the physics-informed classical ranker was not statistically resolved.

### Acquisition strategy and decision value

<table>
<tr>
<td width="50%" align="center">
<a href="figures/Fig02_notebook04_acquisition_policies.png"><img src="figures/Fig02_notebook04_acquisition_policies.png" alt="Comparison of fixed and adaptive energy acquisition policies" width="100%"></a>
<br><strong>Sequential acquisition</strong>
</td>
<td width="50%" align="center">
<a href="figures/Fig05_notebook05_information_vs_regret.png"><img src="figures/Fig05_notebook05_information_vs_regret.png" alt="Fisher-information acquisition compared with fixed top-two selection" width="100%"></a>
<br><strong>Information gain versus regret</strong>
</td>
</tr>
</table>

Adaptive and Fisher-information-based acquisition did not establish consistent superiority over fixed selection at matched query budgets. The [second-query allocation analysis](figures/Fig04_notebook06_decision_value_uncertainty.png) and [candidate-pool size analysis](figures/Fig06_notebook02_two_query_group_heterogeneity.png) further examine decision uncertainty and group heterogeneity.

### Independent periodic DFT and physical reliability

Independent fixed-geometry PBE-D3 calculations in Quantum ESPRESSO reproduced the energy ordering of the selected JAGFOM pair.

| Wavefunction / density cutoff | k-point mesh | Relative energy (kJ/mol per molecule) |
|---|:---:|---:|
| 60 / 600 Ry | 3 × 3 × 3 | +83.05686 |
| 80 / 800 Ry | 3 × 3 × 3 | +83.04186 |

The ordering was preserved across the tested cutoffs, although a cross-method energy-gap discrepancy remained. The Cambridge XXXI and XXXII case studies identified sensitivity to the interatomic potential, geometry preparation, and dispersion treatment. Exhaustive convergence and fully relaxed minima were not established.

[DFT reports](results/notebook_03/) · [Cambridge case studies](results/notebook_07/) · [All manuscript figures](figures/)

## Computational workflow

| Stage | Notebook | Research focus |
|:---:|---|---|
| 01 | [Data provenance and benchmark](notebooks/01_environment_provenance_audit.ipynb) | OMC25 screening and benchmark construction |
| 02 | [Geometry representation and ranking](notebooks/02_geometry_representation_and_methodology.ipynb) | Geometric descriptors, pairwise ranking, internal evaluation |
| 03 | [Atomistic validation](notebooks/03_physical_interpretation_and_atomistic_validation.ipynb) | Structural interpretation and independent periodic DFT |
| 04 | [Sequential acquisition](notebooks/04_decision_directed_sequential_acquisition.ipynb) | Adaptive policies and failure analysis |
| 05 | [Decision-value acquisition](notebooks/05_decision_value_acquisition_design.ipynb) | Information-based acquisition and marginal query value |
| 06 | [Machine-learned interatomic potentials](notebooks/06_deep_learning_and_mlip_crystal_ranking.ipynb) | MACE inference, ranking risk, query allocation |
| 07 | [External physical reliability](notebooks/07_independent_benchmark_and_physical_reliability.ipynb) | Cambridge CSP case studies and physical diagnostics |

## Methods and software

| Component | Tools and methods |
|---|---|
| Crystal structures and geometry | ASE, pymatgen, RDKit, OXtalign |
| Statistical learning | NumPy, pandas, scikit-learn, grouped evaluation and paired bootstrap |
| Interatomic potentials | MACE-OFF23 Small, MACE-MP-0 Small |
| Electronic structure | Quantum ESPRESSO 7.6, PBE-D3, SSSP 1.3.0 PBE Efficiency |
| Scientific visualization | Matplotlib |

See [recorded computational environments](ENVIRONMENT.md) for notebook-specific software versions and runtime configurations.

## Repository contents

| Directory | Contents |
|---|---|
| [notebooks/](notebooks/) | Seven computational notebooks with saved outputs |
| [results/](results/) | 23 selected research records covering all seven notebooks |
| [figures/](figures/) | Six manuscript figures and source provenance |
| [scripts/](scripts/) | Portable figure renderer, historical plotting code and verification report |
| [manifests/](manifests/) | Dataset provenance and initial runtime metadata |

[Artifact inventory](ARTIFACT_INVENTORY.md) · [Figure provenance](FIGURE_PROVENANCE.md) · [Data availability](DATA_AVAILABILITY.md)

## Figure reproduction

The six manuscript figures can be rendered directly from the saved aggregate results, without rerunning computational experiments. In an isolated Python environment:

```sh
python -m pip install -r scripts/requirements-figures.txt
python scripts/reproduce_figures.py --output-dir build/regenerated_figures
```

**Rendering verification:** all six regenerated PNGs matched the original SHA-256 hashes in the recorded test.

[Rendering instructions](scripts/README.md) · [Verification report](scripts/render_test_2026-12-08.json) · [Reproducibility](REPRODUCIBILITY.md)

## Scope and limitations

The benchmark uses stored DFT-derived geometries and recorded reference-energy labels. Retrospective query counts do not measure total computational costs. The evaluated internal test and exploratory Cambridge case studies do not establish general external ranking accuracy, thermodynamic polymorph stability, or prospective DFT savings. Potential MLIP pretraining exposure remains unresolved. Figure-level reproduction has been verified; a complete independent rerun of the underlying computational workflow has not been established.

## Citation and license

**Research preprint**

Orji, D. O. (2026). *Decision Reliability in Molecular-Crystal Energy Ranking: Evaluating Machine-Learning Potentials, Acquisition Strategies, and Physical Validation* (Version 1) [Preprint]. ChemRxiv. https://doi.org/10.26434/chemrxiv.15013732/v1

**Archived research software**

Orji, D. O. (2026). *Decision Reliability in Molecular-Crystal Energy Ranking* (Version 1.0.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.24977446

Citation metadata are available in [CITATION.cff](CITATION.cff). Original software and documentation are distributed under the [MIT License](LICENSE). Third-party datasets, model weights, pseudopotentials and other externally sourced materials retain their respective terms.
