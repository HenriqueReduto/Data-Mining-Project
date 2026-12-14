# Final group notebook — handoff

Updated 12 December 2026. **Only notebook deliverable:** `notebooks/GroupXX_DMI_2627.ipynb` (48 cells, 23 executed code cells, five embedded figures). The four author notebooks are optional exploratory supplements documenting model search, not deliverables or runtime inputs.

## Source baseline

GitHub main commit **0e8143c75f7379f4b410aa6d648b25ad848df3b1**, reconfirmed on 12 December. Analytical sources are the four notebooks in `notebooks/clustering/` (`henrique_school_differences`, `stan_family_context`, `alvaro_habits_performance`, `yassir_school_impact`), shared `notebooks/data_preprocessing.ipynb` and repository raw data. Their historical hashes remain in the final notebook for provenance only. Other branches and uncommitted analytical changes were excluded.

Official requirements were read in the private 12-page `Project_DMI_2026_2027.pdf`, hash `83f1d91f645d4d46930ad43f98df69a6c7a7d620ae95fd79560dd07d306a2796`. The notebook includes a physical-page rubric map. This PDF is a reference, not a runtime dependency.

## Audit: what was already true

All four sections already built explicit matrices and fitted estimators live. None imported/executed author notebooks, loaded saved memberships, or used precomputed score tables as its analysis:

| Perspective | Live matrix | Retained fit | Source settings preserved |
|---|---|---|---|
| Henrique | X_h: 649×9 encoded columns | K-means k=5 | Six z-scores plus full activity indicators; seed 42, 20 starts; Ward k=2 check |
| Stan | X_s: 649×3 | K-means k=4 | parent_edu/home_support/famrel; MinMax; seed 42, 10 starts; Ward k=4 check |
| Alvaro | X_a: 649×6 | K-means k=4 | Habits transformations and StandardScaler; seed 42, 10 starts |
| Yassir | X_y: 649×10 | K-means k=5 | School-specific binary filling, caps/log and MinMax; seed 42, 50 starts; Spectral k=4/30 neighbours and DBSCAN checks |

Normal dependencies on earlier cells were explicit, not hidden state. The earlier notebook nevertheless required a second, prepared CSV solely as a cleaning benchmark, and included copied source-size/score benchmarks as regression assertions.

## What changed

- Removed the prepared-CSV runtime dependency. The raw CSV is loaded once; shared cleaning and four feature matrices are built inside the final notebook.
- Replaced prepared-file comparison with checks that recorded values, IDs, grades, completeness and permitted family corrections are preserved.
- Removed fixed source-size/score benchmark tables and fixed headline assertions. Headline, metrics, profiles and conclusions come from live fitted labels; live-model checks verify prediction/label agreement, matrix shapes, finite values, counts and recalculated silhouettes.
- Added a family-profile chart so all four perspectives have live model-based visuals.
- Made CSV exports optional and disabled by default (`EXPORT_RESULTS=False`). No results file is read; existing result files are neither required nor refreshed by default.
- Updated narrative to identify the final notebook as the sole notebook deliverable and the author notebooks as optional provenance references. Closest-centroid and forced one-to-one profile matches remain distinguished.

## Demonstrated self-containment

Executed a temporary validation copy containing exactly two files:

1. `notebooks/GroupXX_DMI_2627.ipynb`
2. `data/raw/student_data.csv`

There were no exploratory notebooks, prepared CSV, prior outputs, configuration files or repository metadata. After clearing saved outputs, a newly started and explicitly restarted ipykernel passed **23/23 code cells** top to bottom (about 14 seconds). The minimal directory still contained only those two files afterward. Static inspection found exactly one tabular read, the raw CSV. Fingerprint reads also access only that raw file. No network request, author-notebook execution or external absolute path appears in runtime code.

Live checks confirmed four explicit matrices, four freshly fitted K-means models, all 649 IDs, cluster counts 5/4/4/5, identical fit labels and fresh predictions, and school excluded from all four feature matrices. Comparison tables and charts derive from these same objects. School still influences the documented shared/grouped imputation and Yassir's school-specific modes; this limitation remains explicit.

Results reproduced: academic silhouette .2513, family .3987, habits .1788, school-action .3262, spectral .3163. Headline: 50/226 MS (22.12%) versus 30/423 GP (7.09%), gap 15.03 percentage points. Ward: 23.89% MS versus 8.04% GP. DBSCAN assigns 471 students, with 178 noise (27.43%); its .416 silhouette scores assigned students only.

All five embedded chart outputs were generated; the new family chart was visually inspected, and the four retained charts were checked against their previously reviewed outputs. Notebook structure, unique cell IDs, code syntax, sequential counts and absence of saved errors checked. Native VS Code rendering and formal nbformat-schema validation were not performed. The user's open kernel was not controlled.

Runtime: Python 3.14.10; pandas 3.1.1; NumPy 2.5.4; scikit-learn 1.9.1; SciPy 1.18.1; Matplotlib 3.11.2; Seaborn 0.13.2; installed ipykernel/jupyter_client. No packages installed.

## Run and remaining issues

Keep the final notebook inside the project, with `data/raw/student_data.csv`. Select the documented Python environment and **Restart Kernel and Run All**. Input hashing rejects a raw file differing from the pinned main baseline. With exports disabled, results stay inside the notebook. Enable the export flag only if regenerable dashboard/assignment CSVs are wanted; they are products, not inputs.

Still missing: actual group number, full names/student numbers; external dashboard implementation and notebook–dashboard agreement; group review/understanding, presentation and defence arrangements. The in-notebook support framework is the current practical outcome. Source meanings of count blanks and other imputation assumptions remain uncertain. Conditional stability is not prospective or full-pipeline validation. Detailed academic memberships change under tail transformations despite the broad school contrast persisting.

Only the existing final notebook and this handoff were updated. The four supplementary notebooks, existing generated results and unrelated local changes were preserved. No commit, push, PR or submission performed.
