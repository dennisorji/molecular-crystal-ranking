# Decision Reliability in Molecular-Crystal Energy Ranking

Computational research on geometry-based energy ranking, reference-energy acquisition strategies, machine-learned interatomic potentials (MLIPs), and physical validation of molecular-crystal candidates.

**Author:** Dennis Obinna Orji  
**Manuscript:** Preprint in preparation.

## Research overview

The study examines whether geometric descriptors improve minimum-energy candidate selection, whether adaptive acquisition improves decisions at matched query budgets, and how the performance of pretrained MLIPs depends on geometry and dispersion treatment.

## Key findings

- The screened OMC25 benchmark contains 348 ranking groups and 1,154 candidate configurations. On the original frozen internal test (49 groups, 165 candidates), the volume and normalized van der Waals overlap ranker achieved minimum-energy discovery rates of 71.43% and 93.88% at one and two queries, respectively, compared with 61.22% and 85.71% for minimum volume. Only the one-query regret-reduction confidence interval excluded zero among the four reported paired intervals.
- Adaptive and Fisher-information-based acquisition did not establish consistent superiority over fixed selection at matched query budgets.
- MACE-OFF23 improved observed ranking performance in eligible development populations. A two-query advantage over the physics-informed classical ranker was not statistically resolved.
- Independent fixed-geometry PBE-D3 calculations in Quantum ESPRESSO reproduced the energy ordering of the selected JAGFOM pair, with a residual cross-method energy-gap discrepancy. Cambridge crystal structure prediction (CSP) case studies demonstrated sensitivity to the potential, geometry preparation, and dispersion treatment.

## Computational workflow

| Notebook | Analysis |
|---|---|
| [01](notebooks/01_environment_provenance_audit.ipynb) | Data provenance, structural screening, benchmark construction |
| [02](notebooks/02_geometry_representation_and_methodology.ipynb) | Geometric descriptors, pairwise ranking, internal evaluation |
| [03](notebooks/03_physical_interpretation_and_atomistic_validation.ipynb) | Physical interpretation and independent periodic DFT |
| [04](notebooks/04_decision_directed_sequential_acquisition.ipynb) | Sequential acquisition and failure analysis |
| [05](notebooks/05_decision_value_acquisition_design.ipynb) | Decision value and information-based acquisition |
| [06](notebooks/06_deep_learning_and_mlip_crystal_ranking.ipynb) | Pretrained MACE potentials, ranking risk, query allocation |
| [07](notebooks/07_independent_benchmark_and_physical_reliability.ipynb) | Cambridge CSP case studies and physical reliability |

## Repository contents

| Directory or file | Contents |
|---|---|
| [notebooks/](notebooks/) | Seven computational notebooks and saved outputs |
| [results/](results/) | Selected benchmark, acquisition, MLIP, DFT and physical-validation results |
| [figures/](figures/) | Six manuscript figures and provenance manifests |
| [scripts/](scripts/) | Figure-rendering code, dependencies and verification report |
| [manifests/](manifests/) | OMC25 source provenance and initial computational environment |
| [ARTIFACT_INVENTORY.md](ARTIFACT_INVENTORY.md) | Inventory of available research artifacts |
| [ENVIRONMENT.md](ENVIRONMENT.md) | Recorded computational environments |

## Figure reproduction

Install the plotting dependencies in an isolated Python environment and run:

```sh
python -m pip install -r scripts/requirements-figures.txt
python scripts/reproduce_figures.py --output-dir build/regenerated_figures
```

The [rendering verification report](scripts/render_test_2026-12-08.json) records exact SHA-256 matches for all six PNGs. See [plotting instructions](scripts/README.md) and [figure provenance](FIGURE_PROVENANCE.md).

## Scope and limitations

The benchmark uses stored DFT-derived geometries and recorded reference-energy labels. Retrospective query counts do not represent measured computational costs. The internal test and Cambridge case studies do not establish thermodynamic polymorph stability, comprehensive external energy-ranking accuracy, or prospective DFT savings. Possible MLIP pretraining exposure remains unresolved. Figure rendering is reproducible from the available aggregate results; a complete independent rerun of the computational workflow has not been established.

## Citation and license

See [CITATION.cff](CITATION.cff), [REPRODUCIBILITY.md](REPRODUCIBILITY.md), and [DATA_AVAILABILITY.md](DATA_AVAILABILITY.md). The [MIT License](LICENSE) applies to original software and documentation. Third-party datasets, model weights, pseudopotentials, and other externally sourced materials retain their respective terms.
