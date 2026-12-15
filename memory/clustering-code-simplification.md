# Clustering code simplification

Updated 15 December 2026 at the user's request. Coding references are recorded here, outside the analytical notebooks.

## What changed

- [Integrated clustering](../notebooks/clustering.ipynb): explicit numerical/categorical feature lists; separate parent mappings and intermediate values; ordinary school/feature loops for binary imputation; explicit random-start loops; shorter cells with English purpose headings and stage comments.
- [School comparison](../notebooks/clustering/henrique_school_differences.ipynb): replaced the multi-algorithm dispatch function with visible fits for each method; replaced three-dimensional SOM distance broadcasting with `som.winner` and a student loop; expanded density-settings construction and bootstrap evaluation into ordinary loops.
- Both notebooks retain their analytical structure, student population, feature sets/order, imputation choices, scaling, transformations, selected models, candidate grids, random seeds, starts, stability procedures, denominators and substantive conclusions.
- Family Ward/K-means comparison now displays the membership cross-tab and ARI instead of an optimized matched-student count. This removes the label-matching solver without changing either partition. Cluster numbers still have no identity across methods.
- The school notebook now pins HDBSCAN `copy=False`, matching the current default and avoiding the warning about a future default change. Global warning suppression was removed.
- Compact custom functions, lambda expressions and comprehension syntax have been removed from the delivered notebook code. Basic loops and dictionaries remain where they make repeated model comparisons explicit.
- Coding-course references are absent from notebook prose. The existing analytical explanations of assumptions, limitations and model choices remain.

## Coding patterns consulted

These are style and implementation references, not evidence that a course exercise's feature set, cluster count or threshold is appropriate for this project.

| Source archive and exact member | Zero-based cells inspected | Pattern used |
|---|---|---|
| `labs/Practical 4 - KMeans.zip` → `KMeans/K_Means.ipynb` | 17 | Scale selected columns, then reconstruct a labelled DataFrame. |
| Same member | 26, 28 | Loop over k, construct and fit a model, collect results and compare them. |
| Same member | 32, 34 | Build hierarchical linkage explicitly. |
| Same member | 40, 44, 47 | Seeded K-means, attach fitted labels, then group original-unit measurements for interpretation. |
| Same member | 79, 84 | Mixed-data roles and explicit categorical positions for K-Prototypes. |
| `labs/Practical 2 - Data Preprocessing.zip` → `Practical 2 - Data Preprocessing/1- Data Preprocessing/Data_Preprocessing.ipynb` | 27, 56, 58, 79, 81 | Work on copies, show before/after checks and keep filling steps explicit. |

[Course modelling guidance](course-reference/modelling.md), [preprocessing guidance](course-reference/preprocessing.md) and [visualization guidance](course-reference/visualization.md) supplied the project adaptations. Resampling, density coverage and Spectral checks remain extensions retained from the existing analysis; these notebook lab cells are not presented as implementations of those checks.

## Validation actually performed

The before/after comparison uses the local working files captured before this refactor, including the already approved school-median parental-education treatment. It is not a new remote-main-only audit.

1. Inspected both notebooks before execution and copied them with the prepared CSV into an isolated validation tree.
2. Executed each original notebook in a separate fresh Python kernel to establish a live baseline.
3. Executed each simplified notebook top to bottom in a separate fresh Python kernel. Runtime input was the copied prepared CSV; neither notebook imports or executes another notebook or loads saved model results.
4. Compared 31 captured result objects for the integrated notebook and 10 for the school notebook: matrices, student assignments, profiles, candidate metrics, stability summaries, school prevalence, density results and cross-perspective tables. Integers and labels match; floating-point comparisons use tolerance `1e-10`.
5. Compared all seven embedded PNG charts with the fresh original runs: identical PNG hashes. The main school-prevalence chart and the two-school profile heatmap were also visually inspected.
6. Checked code syntax, unique cell IDs, a preceding Markdown cell for every code cell, sequential execution counts, absence of saved error outputs and absence of custom functions/lambdas/comprehensions.
7. Checked input and unrelated-notebook hashes before publication. No packages were installed and no staging, commit, push or submission was performed.

| Notebook | Executed code cells | Maximum code-cell lines | Figures | Captured result objects matching baseline |
|---|---:|---:|---:|---:|
| `notebooks/clustering.ipynb` | 38 | 30 | 5 | 31 |
| `notebooks/clustering/henrique_school_differences.ipynb` | 21 | 24 | 2 | 10 |

Validation used Python 3.14.10 through `jupyter_client` and fresh `ipykernel` processes, with numerical thread counts limited to one. The installed environment lacks `nbformat`/`nbclient`; validation used notebook JSON checks rather than formal nbformat-schema validation. The user's open VS Code kernel was not controlled, and native VS Code rendering was not tested.

The simplification preserves existing assumptions and limitations. It does not resolve source meanings of blank counts, establish full-pipeline stability or evaluate the proposed missing-value sensitivity comparison.

## Current cell map

Positions are zero-based JSON cell indices, not execution numbers.

| Integrated notebook step | Cells |
|---|---|
| Imports and loading | 2, 4 |
| School feature roles and scaling | 6, 8 |
| Family preparation, including school-median education | 10 |
| Habits preparation | 12 |
| Support preparation and school-specific binary filling | 14, 16 |
| Matrix checks | 18 |
| School k/stability comparison and selected fit | 20, 22 |
| School category summaries, prevalence, headline and grade summaries | 24, 26, 28, 30 |
| Separate-school checks | 32 |
| Family tree, profiles, agreement, stability and chart | 35, 37, 39, 41, 43 |
| Habits fits, chart, bootstrap comparison and school summaries | 46, 48, 50, 52 |
| Support fits, profiles and alternative-model profiles | 55, 57, 59 |
| Spectral neighbourhood/seeds, DBSCAN and coverage comparisons | 61, 63, 65, 67, 69 |
| Cross-perspective overlaps, signals and preservation checks | 72, 74, 76, 78, 80 |

| School notebook step | Cells |
|---|---|
| Imports, loading, feature roles and scaling | 2, 4, 6, 8 |
| Shared trees/mixed input and SOM training | 10, 12 |
| K-means, hierarchical, K-Prototypes, SOM, Spectral and GMM candidates | 14, 16, 18, 20, 22, 24 |
| Candidate metrics and density coverage | 26, 28 |
| Bootstrap stability | 31 |
| Selected fit and category profiles | 33, 35 |
| School heatmaps, original-unit summaries and prevalence | 37, 39, 41 |
| Cross-model/k outcome-prevalence sensitivity | 43 |

## Run order

Generate the prepared CSV with `notebooks/preprocessing.ipynb` first. Restart and run `notebooks/clustering.ipynb` for the integrated analysis. The school-comparison notebook is independent and can be run separately for its wider model search. Its execution is not required by the integrated notebook.


## File and environment snapshot

| File | Before SHA-256 | Executed simplified SHA-256 |
|---|---|---|
| `notebooks/clustering.ipynb` | `b8bab93180ddc6b12154b9d9eb9d68ad9392352f52fcec0443a8c7e525e37576` | `e83f23a0829eefd0434708cbc81fe03b784fe4e92ca4249f8bdacccdccdae012` |
| `notebooks/clustering/henrique_school_differences.ipynb` | `26a2a0231d92baa7ec5f392255f86b3b1b57ade66323942d572da05c1f70cdb0` | `341c9cf21a6a958f8f101ba8e22f6fab35afa29bcd25b4cec941ad5827b366cd` |

Prepared CSV SHA-256: `5233b4a5b576ad0e6e1e5487ae913874119dffc0f5929ce137b8db550b82475c`.

Runtime package versions: numpy 2.5.4, pandas 3.1.1, scikit-learn 1.9.1, scipy 1.18.1, matplotlib 3.11.2, seaborn 0.13.2, minisom 2.3.6, kmodes 0.12.2, jupyter_client 8.10.0, ipykernel 7.4.0.
