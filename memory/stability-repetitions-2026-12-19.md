# Stability repetition test ? 19 December 2026

Compared 20, 50 and 100 repetitions using nested prefixes of seeds 0?99. Every sample retains 80% of students without replacement. Numerical preparation, imputation, model seeds, starts, inputs and final cluster counts stay fixed. All notebook/CSV hashes were preserved.

## Scope and reproducibility

The standalone experiment executes preparation from the current `03_clustering_analysis.ipynb`, then evaluates K-Means k=2?8 for each perspective, Ward k=3 Background/k=4 Access, Spectral k=4 Habits with 30 neighbours, and Background plus occupations k=3. K-Prototypes uses separate code and was not included. No notebook code, outputs, selected model or data were changed.

Run `python outputs/stability_repetitions/run_test.py` from the project root. Results: `outputs/stability_repetitions/per_sample.csv`, `summary.csv`, `selected_models.csv` and `timings.csv`. All original 20-repeat count curves and primary method results reproduced numerically (tolerance 1e-12). The 2,500 sample fits and reference fits took approximately 98.5 seconds, excluding imports/preparation, with numerical-library threads limited to one. Runtime versions are in `versions.json`. This does not validate the selected VS Code kernel.

## Mean resampling ARI

| Perspective | Method | 20 | 50 | 100 |
|---|---|---:|---:|---:|
| Access | K-Means | 0.9594 | 0.9468 | 0.9470 |
| Access | Ward | 0.3537 | 0.3873 | 0.4089 |
| Background | K-Means | 0.9914 | 0.9893 | 0.9890 |
| Background | K-Means + occupations | 0.9859 | 0.9778 | 0.9704 |
| Background | Ward | 0.5792 | 0.5415 | 0.5371 |
| Habits | K-Means | 0.7405 | 0.6480 | 0.6401 |
| Habits | Spectral | 0.8808 | 0.8717 | 0.8726 |

## Findings

- Background k=3 and Access k=4 remain the highest-mean-stability K-Means counts at all three budgets. K-Means remains substantially more stable than Ward.
- Habits k=4 falls from 0.7405 to 0.6480 to 0.6401. Spectral stays at 0.8808/0.8717/0.8726. The four-profile K-Means solution remains descriptive, but evidence for its stability is weaker than the 20-repeat estimate suggested.
- Habits k=2 is highest at every budget (100-repeat mean 0.8970). At 100 repetitions, k=3 (0.7300) and k=5 (0.7307) also exceed k=4 (0.6401). Four must not be described as a stability optimum.
- Background with occupations remains slightly less stable than the six-input baseline (0.9704 versus 0.9890 at 100 repetitions); the simpler feature selection remains supported by this check.
- Extending the same test does not alter the full-cohort fits, their memberships, names or post-fit outcome summaries. It changes the strength and wording of robustness claims.

## Habits follow-up

A focused replay of the same 100 K-Means fits matched each sample partition to the full fit by maximum overlap. `check_habits.py`, `habits_retention_per_sample.csv` and `habits_retention.csv` retain the code/results. Mean matched retention at 100 samples: H1 78.14%, H2 95.82%, H3 82.35%, H4 83.10%. H2 is the most consistent individual profile; the loss is not confined to H1/H3. Retention and ARI are different measures and neither is accuracy.

## Recommendation and limits

Recommend 100 repetitions for final reporting of `evaluate`, and 20 or 50 for exploratory iteration. This is a recommendation, not an adopted notebook change. Fifty captures most of the Habits mean shift, but does not establish convergence for every method: Access Ward still changes from 0.3873 to 0.4089 between 50 and 100.

The course basis remains ARI and resampling stability (recorded lecture guide pages 80?85); the guide records 100 repeats as a class example, not a mandatory threshold. This test remains conditional on fixed preprocessing. Nested prefixes are not three independent experiments, and lower observed minima with more repetitions are expected when additional weak samples are encountered. No full-pipeline or prospective validity was tested.
