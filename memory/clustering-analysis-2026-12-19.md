# Clustering analysis draft — 19 December 2026

## Latest approved structural revision

The current `notebooks/final/03_clustering_analysis.ipynb` has **87 cells: 37 code
and 50 Markdown**. All 37 code cells passed top to bottom in a fresh local Jupyter
kernel from `notebooks/final/`; outputs were saved and all 14 figures reviewed.
The selected VS Code kernel and the full 01→02→03 sequence remain unverified.

- Both K-Prototypes constructors use Cao. Five-/20-start checks and 20 resamples
  are retained; K-Means/Ward/Spectral use the current 100-repeat evaluator.
- Access codes are A1–A4 in definitions, prose, tables and plots (user decision).
  A1's name is corrected to "No Support Constraints"; the other ten names are
  unchanged, with explicit limitations where names imply unmeasured traits.
- Removed the four density blocks, their helper, unused imports, saved outputs
  and method references. Retained the Spectral neighbour-sensitivity analysis.
- The notebook mentions only 01 and 02 and cites no course material (user decision);
  Sources keeps 01/02 and the kmodes/scikit-learn implementation references.
  A scan of all sources and saved outputs found no other notebook or course reference.
- Removed separate-school fits and local-versus-pooled ARI. The one-argument
  `show_schools(profile)` retains pooled-label counts and within-school percentages.
- Added one concise naming-conclusion cell per perspective, explaining all eleven
  cluster names using freshly computed profile means. No support interventions.
- Renumbered subsections and preserved the user's existing three PCA conclusions.

Rebuilt the pre-edit selected fits independently from the captured notebook source:
exact prepared matrices and numeric memberships match for all three perspectives.
Names match after the requested A prefix and A1 spelling change. Verified counts 3/4/4, grade
difference formulas, full school denominators, syntax, links, cell IDs, removals and
absence of saved errors. Original 01–03 notebooks and raw/clean CSV hashes match the
pre-edit snapshot. No packages were installed; numerical-library threads were limited
to one in the assistant run.

Reproducible maintenance artifacts: `outputs/clustering-revision-2026-12-19/` (Codex's
structural revision) and `outputs/clustering-rename-2026-12-19/` (A1–A4 rename, typo,
wording and Sources clean-up: `apply_rename.py`, `run.py`, `apply_wording.py`, `finish.py`,
`scan_mentions.py`, `evidence.json`, `checks.json` and the 14 figure previews). The evidence and notebook are the current result;
earlier implementation sections below record historical iterations.

### Current comparison

| Perspective | Method | Silhouette | Mean resampling ARI | Minimum ARI |
|---|---|---:|---:|---:|
| Background | K-Means | 0.282 | 0.989 | 0.948 |
| Background | Ward | 0.228 | 0.537 | 0.190 |
| Background | K-Prototypes | 0.281 | 0.990 | 0.937 |
| Access | K-Means | 0.233 | 0.947 | 0.832 |
| Access | Ward | 0.166 | 0.409 | 0.118 |
| Access | K-Prototypes | 0.233 | 0.935 | 0.823 |
| Habits | K-Means | 0.178 | 0.640 | 0.350 |
| Habits | Spectral | 0.173 | 0.873 | 0.486 |
| Habits | K-Prototypes | 0.178 | 0.804 | 0.381 |

Stability remains conditional on fixed preparation. PCA is a display only. The retained four Habits groups preserve descriptive detail rather than maximise stability.

## Loading simplification

At the user's request, Section 0.1 now only loads `../../data/processed/student_data_clean.csv` and sets `student_data`, `original_data` and `school_totals`. It contains no folder search, assertions or displays. Run from `notebooks/final/`; the loader was independently checked against the same CSV. The former loading output was cleared. Other modelling code and outputs are preserved.

## Occupation-sensitivity revision

The current notebook has 89 cells (41 code, 48 Markdown). At the user's request,
added a separate Background model with Mjob/Fjob while preserving the selected
six inputs, three groups and names. Adapted the historical combined notebook's
cells 42–46: school-mode estimates, full indicators and unchanged original scaling.
The added ten indicators increase the matrix from 7 to 17 columns. ARI is 1.000;
zero students change groups after matching. Mean conditional resampling ARI is
0.991 for the selected model and 0.986 with occupations. Own-matrix silhouettes
are 0.282 and 0.190; these use different geometries and are not directly ranked.

Both added code cells passed with their dependencies in a fresh local Jupyter
kernel; outputs were saved. All original code and saved outputs were preserved.
The full extended notebook was not rerun: the earlier full run below covers the
original 39 code cells. Checked syntax, IDs, links, saved errors and original-file
hashes. The scenario left selected matrices, labels, names and shared data unchanged.
Section 0.2 links directly to the new occupation-sensitivity subsection.

## Initial implementation and validation

`notebooks/final/03_clustering_analysis.ipynb` is a separate, independently runnable
draft following the original 03 structure. It has 84 cells (39 code, 45 Markdown).
The original 01–03 notebooks and raw/clean CSV hashes were preserved.

## Scope and source mapping

- Same 19 inputs, transformations, final K-Means settings, counts 3/4/4, assignments
  and cluster-name strings as `03_final_clustering.ipynb`. New internal variables
  use `access`/`access_*`; `famsup`/`schoolsup` remain CSV column names.
- Practical 4 actual ZIP source inspected: `KMeans/K_Means.ipynb`, cells 32, 40,
  43, 79, 84 and 88, alongside the course modelling guide. Numeric scaling, elbow,
  Ward and profiling references remain cells 13–17, 26/28, 32–47 and 79–92.
- The three supplementary comparison notebooks supply the mixed-data and overlap
  patterns. Density uses a new small predeclared grid, independent of final counts:
  DBSCAN tenth-neighbour distance quantiles .70/.85/.95; HDBSCAN minimum cluster
  sizes 20/40/60, all with min_samples=10. All six settings are reported.
- K-Prototypes checks five and 20 starts on the same 20 subsamples; the summary
  uses 20 starts. Five-start local solutions had poorer Background resampling
  agreement; three focused subsamples improved cost and ARI with 20 starts.
- Kept methodological validation and statistical profiles; omitted intervention
  narratives, early-contact rules, unsupported carried-over claims, and planning
  combinations. Educational interpretation is deferred to a future 04 notebook.

## Checks performed

All 39 code cells passed top to bottom in a fresh local Jupyter kernel from
`notebooks/final/`, with outputs saved. Fourteen figures were visually reviewed:
three count panels, two Ward trees, three PCA/silhouette panels and six outcome
figures. Tables, notebook IDs, syntax, links, output errors and internal variable
names were checked. Every code cell has a Markdown introduction.

The original 03 preparation and selected fits were executed independently in a
separate namespace: exact matrices, memberships, profile names and row alignment
matched. Independently checked every cluster-versus-rest mean by direct row filtering,
school percentage denominators, grade-difference formulas, density coverage/noise,
and negative silhouette totals (15 Background, 34 Access, 30 Habits).

The runner limited numerical-library threads to one for its execution budget.
No packages were installed. This is separate-runtime validation, not validation
of the user's selected VS Code kernel or of the complete 01→02→03 pipeline.

## Executed summary

| Perspective | Method | Silhouette | Mean resampling ARI | Minimum ARI |
|---|---|---:|---:|---:|
| Background | K-Means | 0.282 | 0.991 | 0.970 |
| Background | Ward | 0.228 | 0.579 | 0.312 |
| Background | K-Prototypes | 0.281 | 0.987 | 0.937 |
| Access | K-Means | 0.233 | 0.959 | 0.885 |
| Access | Ward | 0.166 | 0.354 | 0.142 |
| Access | K-Prototypes | 0.233 | 0.936 | 0.811 |
| Habits | K-Means | 0.178 | 0.741 | 0.374 |
| Habits | Spectral | 0.173 | 0.881 | 0.668 |
| Habits | K-Prototypes | 0.178 | 0.778 | 0.370 |

Runtime versions: Python 3.14.10, pandas 3.1.1, NumPy 2.5.4, scikit-learn 1.9.1, kmodes 0.12.2, SciPy 1.18.1, Matplotlib 3.11.2, seaborn 0.13.2.

Stability holds preprocessing fixed. Feature choice, imputation, family-size correction,
caps and distance weights were not varied. Density results are exploratory; DBCV
was not calculated. Silhouette does not establish density-method inferiority.

Course-source gaps in this checkout: the lecture PDF folder and Practical 5 ZIP,
`memory/data-audit.md` and `memory/prior-experiments.md` are absent. Practical 1–4
ZIPs are present. Density page references use the existing course guide; no missing
history or lecture contents were reconstructed.

## Spectral definition refactor

At the user's request, `spectral_model(k, neighbours=30)` now defines the Spectral configuration in Section 0.7, alongside the Ward and comparison helpers. Section 3.3 and the neighbour-sensitivity loop call that function; neither directly constructs SpectralClustering. The current user-edited evaluator has 100 repetitions. A fresh standalone dependency run reproduced the prior 100-repeat Habits K-Means/Spectral mean and minimum ARIs, and model parameters matched for 10/20/30/50 neighbours. This was not a full notebook rerun. Original features, counts, names and saved outputs were preserved.

## Cao initialization revision

At the user's request, both K-Prototypes constructors in Section 0.8 now use `init='Cao'`, matching Practical 4 cell 86. Features, numerical preparation, gamma policy, cluster counts, seeds, five-/20-start comparison and 20-subsample budget were preserved. All three K-Prototypes comparisons passed in separate fresh kernels, with matrix, selected-label and shared-data preservation checks. Updated their saved outputs and the relevant conclusions. The original K-Means feature/name/count definitions are unchanged.

| Perspective | Full-cohort ARI vs K-Means | Mean resampling ARI | Minimum ARI |
|---|---:|---:|---:|
| Background | 0.988 | 0.990 | 0.937 |
| Access | 0.990 | 0.935 | 0.823 |
| Habits | 0.910 | 0.804 | 0.381 |

These rows use 20 starts and 20 resamples. Primary K-Means/Ward/Spectral tables and the final summary were refreshed using the current 100-repeat evaluator in a fresh dependency run. Section 4.2 explicitly distinguishes the two evaluation budgets. Updated conclusions reflect the verified 100-repeat primary results instead of old 20-repeat estimates. Ward figures match the prior saved plots. This was targeted validation, not a full top-to-bottom notebook run. Full original implementation results above are historical, including Huang scores.

## PCA feature representation

Read-only calculation on the current prepared matrices, using exactly `PCA(n_components=2)` as in `show_overlap`. PC1/PC2 explain 38.708%/24.863% for Background (63.571% combined), 29.078%/27.953% for Access (57.031%), and 31.396%/20.777% for Habits (52.173%). Tables are in `outputs/pca-feature-representation/`: `features.csv` and `explained_variance.csv`, with one CSV per perspective.

Per-axis contribution is 100 times the squared component coefficient, summed over the two address indicators for the original address feature. Feature representation in the two-axis view is captured feature variance divided by original feature variance, using matching sample-variance denominators. Independently checked this against reconstruction residual variance; per-axis contributions sum to 100%, retained fractions remain between 0 and 100%, and the notebook hash was preserved.

Background retains 96.98% of parental-education variance, but only 2.43% nursery and 0.88% Pstatus. Access retains 99.73% of famrel but approximately 0.10?0.14% of famsup/schoolsup/paid. Habits retains 35.88% of study-time variance and 2.34% of activities. These describe the prepared-space projection, not causal relevance or clustering importance. PCA plots underrepresent several original features and should not independently establish separation.

## Habits Ward-versus-Spectral experiment

At the user's request, tested Ward as a possible replacement for Spectral in Section 3.3. Standalone test used the current six-column Habits matrix, four groups and 100 fixed-preparation 80% subsamples, seeds 0?99. K-Means and Spectral reproduced the existing 100-repeat baseline. No notebook edits or pending structural changes were applied. Reproducible script and results: `outputs/habits_ward_test/run_test.py`, `summary.csv`, `ward_memberships.csv`, `ward_profiles.csv`, `validation.json`.

| Model | Silhouette | Mean resampling ARI | Minimum ARI | ARI vs K-Means | Negative silhouettes |
|---|---:|---:|---:|---:|---:|
| K-Means | 0.178 | 0.640 | 0.350 | 1.000 | 30 |
| Ward | 0.137 | 0.356 | 0.165 | 0.305 | 92 |
| Spectral | 0.173 | 0.873 | 0.486 | 0.820 | 58 |

Ward group sizes are 269/137/105/138. The largest group includes 109 H1 and 133 H3 students; Ward retains a high-study group containing 90 of 106 H2 students, but reorganises the other routine profiles. Ward agreement after matching is 62.25%, versus 93.07% for Spectral; these are agreement measures, not correctness.

Recommendation: retain Spectral as the stronger stability alternative for Habits, or include Ward as a brief additional hierarchical comparison. Ward is a valid same-geometry comparator, but it does not offer a more stable four-group solution here. Spectral has more negative silhouettes than K-Means despite higher resampling stability, so no universal metric winner is asserted. The test is conditional on fixed preparation and does not establish true student types.

## Spectral agreement in Background and Access

Read-only follow-up used the same selected matrices, counts 3/4/4, Spectral with 30 neighbours, and 100 fixed-preparation 80% subsamples. Reproducible script/results: `outputs/habits_ward_test/check_other_perspectives.py` and `other_perspectives.csv`. Notebook hash and shared data were preserved.

| Perspective | Ward ARI vs K-Means | Spectral ARI vs K-Means | Ward mean stability | Spectral mean stability |
|---|---:|---:|---:|---:|
| Background | 0.5231 | 0.0195 | 0.5371 | 0.7403 |
| Access | 0.3741 | 0.3255 | 0.4089 | 0.4258 |
| Habits (previous test) | 0.3054 | 0.8197 | 0.3562 | 0.8726 |

For the tested settings, Ward reproduces the selected K-Means partition more closely in Background and Access; Spectral does so in Habits. Spectral has higher resampling stability in these tests, which is distinct from agreement with K-Means. The Background result is particularly clear: a stable alternative can produce a very different partition. Agreement alone is not model quality and does not justify choosing whichever method most closely copies K-Means. No uniform algorithm change was adopted.
