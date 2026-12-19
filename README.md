**School-specific perspectives, 17 December 2026.** [Independent GP/MS fits](notebooks/clustering/school_specific_perspectives.ipynb) compare Background, Support and Habits within each school. Shared preparation, K-means/Ward candidates and provisional reference counts; generated tables go to `outputs/school_specific_perspectives/`. Run from any project folder using the prepared CSV. Requires the main scientific Python packages; selected VS Code kernel validation remains pending.

# Data Mining I - Student segmentation

**Clustering analysis, revised 19 December 2026.** [03_clustering_analysis.ipynb](notebooks/final/03_clustering_analysis.ipynb) is a standalone 87-cell analysis of Background, Access and Habits with unchanged selected features, memberships and counts 3/4/4. It uses Cao for K-Prototypes and A1–A4 for Access codes, explains every cluster name, retains Ward/Spectral comparisons, overlap diagnostics, post-fit outcomes and school counts/shares, and omits density sections and separate-school clustering checks. It mentions only notebooks 01 and 02 and cites no course material. Run [01_data_preprocessing.ipynb](notebooks/final/01_data_preprocessing.ipynb) first, then run this notebook from `notebooks/final/` with `data/processed/student_data_clean.csv` available. It additionally requires `kmodes`. All 37 code cells passed in a fresh local Jupyter kernel, with outputs saved and 14 figures reviewed. Original notebooks and CSVs were preserved. Primary stability uses 100 repetitions; K-Prototypes uses 20 resamples. Educational interventions remain for a later 04 notebook. Selected VS Code kernel validation is pending. [Sources and validation](memory/clustering-analysis-2026-12-19.md).

**Final exploration, revised 19 December 2026.** [02_data_exploration.ipynb](notebooks/final/02_data_exploration.ipynb) examines all 33 original features plus two calculated grade differences through correlations, categorical associations and thematic comparisons. Run [01](notebooks/final/01_data_preprocessing.ipynb) from `notebooks/final/` to create `data/processed/student_data_clean.csv`; 02 and [03](notebooks/final/03_final_clustering.ipynb) locate that file from any folder inside the project. All 18 exploration code cells passed in a fresh local Python 3.14.10 Jupyter kernel outside VS Code, with revised supporting tables and conclusions plus 19 figures saved, including the association heatmaps and existing school-specific views. Dependencies and versions appear in 02's first output. No packages were installed; the selected VS Code kernel remains unvalidated. [Source mapping and checks](memory/exploration-2026-12-18.md).

**Model comparisons, 16 December 2026.** Start with [feature checks](notebooks/feature_checks.ipynb), then open [Background](notebooks/clustering/background.ipynb), [Support](notebooks/clustering/support.ipynb) or [Habits](notebooks/clustering/habits.ipynb). Each runs independently from the project root or its own folder using `data/processed/student_data_preprocessed.csv`. The [combined analysis](notebooks/final_clustering.ipynb) supplies the preparation and reference profiles. The comparisons require kmodes, scikit-fuzzy and SOMPY in addition to the main notebook packages. The first import and model setup outputs record versions. The local SOMPY installation uses the NumPy compatibility change from `np.Inf` to `np.inf`.

**Background, Support and Habits, 16 December 2026.** [New notebook](notebooks/background_support_habits.ipynb) uses 6, 7 and 6 inputs respectively. Paid lessons belong to Support. Run from inside the project with `data/processed/student_data_preprocessed.csv`. All 61 code cells ran in a fresh Python 3.13.17 Jupyter kernel from the project root outside VS Code. Versions appear in the first output. Section 0 explains every exclusion. Sections 1.4, 2.4 and 3.4 report all 19 inputs by profile alongside cohort averages. Section 1.4 tests adding parental occupations. Section 1 also compares aspirations after clustering and checks the early flag against age and prior failures. Sections 4–5 use the 16 Support × Habits pairs to plan follow-up.

**Three perspectives, 16 December 2026.** [Student Background, Family Context and Habits & Activities](notebooks/three_perspectives.ipynb) reads `data/processed/student_data_preprocessed.csv`. Run all cells from a folder inside the project. All 56 code cells ran in a fresh Python 3.13.17 Jupyter kernel from the project root outside VS Code. Package versions appear in the first output. Sections 1.6–1.8 trace the proposed B4 check-in through the G2 update and evaluate both against G3. Sections 3.5 and 3.6 describe self-rated health and parental teaching occupations after clustering. Section 4 maps both stages across 25 Family × Habits combinations and compares two labels against 12 inputs on held-out students. Section 5 links recorded circumstances to possible offers.

**Two-profile analysis, 15 December 2026.** [Final clustering](notebooks/final_clustering.ipynb) reads `data/processed/student_data_preprocessed.csv` from the project root or a notebook folder. All 46 code cells ran from the root in a fresh local Python 3.13.17 Jupyter kernel outside VS Code. The first code cell reports package versions. Section 4.4 compares the 25 Family × Habits & Access combinations with the three school profiles. Sections 2–3 compare K-means with Ward and spectral clustering respectively. The separate three-profile combinations notebook uses the previous design.

**Access and support, 15 December 2026.** [Yassir's annex](notebooks/clustering/yassir_school_impact.ipynb), [section 4 of clustering](notebooks/clustering.ipynb) and [the combinations notebook](notebooks/cluster_combinations.ipynb) use five inputs and reserve G3 for reporting. All three produced identical access profiles in fresh local Python 3.13.17 Jupyter kernels from the root using the prepared CSV. The two final variants still use the earlier ten-input model.

**Family update, 15 December 2026.** Run [the Family annex](notebooks/clustering/stan_family_context.ipynb) and [the combined analysis](notebooks/cluster_combinations.ipynb) from the root with `data/processed/student_data_preprocessed.csv`. Both use four K-means groups from parental education, family relationships, family size and educational support. The combined notebook refreshes `outputs/cluster_combinations.png`. Both final clustering notebooks use the same assignments. The separate `notebooks/clustering.ipynb` compares Ward with K-means and reports Ward profiles. All five ran in fresh local Python 3.13.17 Jupyter kernels outside VS Code.

Coursework project exploring academic performance, engagement and contextual profiles among students at two Portuguese secondary schools. The workspace also supports guided Python learning through small notebook cells and explanations based on the supplied labs.

Read [the project brief](docs/project-brief.md) for requirements, [PLAN.md](PLAN.md) for recorded progress and pending decisions, and [AGENTS.md](AGENTS.md) for project working rules. Some older plan and memory entries describe previous layouts. The paths below reflect the workspace inspected on 15 November 2026.

## Current notebooks

New family-size retention variants (17 November): [exploration](notebooks/aitest/data_exploration_famsize.ipynb) and [preprocessing](notebooks/aitest/data_preprocessing_famsize.ipynb). These preserve positive recorded sizes and evaluate a provisional group-median treatment for zero/missing counts under the user-supplied definition excluding the student. Both load raw input independently and accept the project root or `notebooks/` as the working directory. Preprocessing exports separately to `outputs/famsize_scenario/`, including a per-row audit. Existing notebooks remain unchanged. Review correction assumptions and rerun in the selected VS Code kernel before adoption. This variant changes the earlier exclusion direction; the historical descriptions below may refer to the earlier pipeline.

| Notebook | Purpose and status |
| --- | --- |
| [data_exploration.ipynb](notebooks/data_exploration.ipynb) | Working exploration of distributions, missingness, family comparisons, grades and relationships. |
| [data_preprocessing.ipynb](notebooks/data_preprocessing.ipynb) | Earlier preprocessing notebook. Currently references `student_data` without defining it, so fresh-session execution needs correction. |
| [GroupXX_DMI_2627_Preprocessing.ipynb](notebooks/aitest/GroupXX_DMI_2627_Preprocessing.ipynb) | Standalone preprocessing draft with documented assumptions, before/after checks and prepared CSV export. |
| [henrique_school_differences_Claude.ipynb](notebooks/clustering/henrique_school_differences_Claude.ipynb) | GP/MS comparison (revised 2026-12-15): 28 features with total_alc, all available clustering models compared, K-means k=4 profiles and prevalence by school. Executed with saved outputs. |
| [GroupXX_DMI_2627_Modelling.ipynb](notebooks/aitest/GroupXX_DMI_2627_Modelling.ipynb) | Executed model experiments covering K-means, Ward hierarchical clustering, DBSCAN, SOM and RFM applicability. Includes profiles and sensitivity comparisons. |
| [GroupXX_DMI_2627_EDA.ipynb](notebooks/reference/GroupXX_DMI_2627_EDA.ipynb) | Earlier combined EDA/preprocessing version. Contains conflicting treatments and a loader assigning `df` while printing `data.shape`. Review before reuse. |

The two `aitest/` notebooks are reviewable experimental drafts. Family-size exclusion and several imputation and modelling choices remain provisional. Their location does not establish final submission status.

## Course sources updated on 2 December 2026

The six newly supplied course files are preserved byte-for-byte: Practical 3, 4 and 5 ZIPs in `labs/`, and association-rules/RFM, Clustering I and SOM lecture PDFs in `docs/references/private/course/`. These folders remain ignored; no tracking exception was introduced.

Read [the verified course-source supplement](memory/course-reference/course-update-2026-12-02.md) for hashes, nine exact notebook members, zero-based cell indexes, physical PDF pages and project adaptations. It documents the Practical 5 SOMPY baseline, lecture-supported z-scores/QE/TE/overlays, spectral clustering coverage and RFM limitations. Course examples do not select project settings or authorize installing/downgrading packages. ZIP CRC/JSON, preservation hashes and representative PDF renders were checked; course notebooks were not executed. Source availability statements elsewhere in this README describe older inspections; Practical 1/2 archives and experiment-history memory remain missing.

### Final class: density-based and soft clustering

The user supplied `DMI_Density_and_Soft_Clustering_2627.pdf` as the last class. Its unchanged, hash-verified copy is in `docs/references/private/course/` (112 pages). Read [the final-class agent reference](memory/course-reference/density-soft-final-class.md) for density/soft methods, GMM versus FCM, BIC, silhouette limitations, density validation and resampling stability. This brings the source inventory to four lecture PDFs and three ZIP archives. Course coverage is distinct from mandatory project requirements. No experiments or installations were performed during this documentation update.

## Running the notebooks

Open the project root in VS Code and select the intended Python kernel. The notebook paths currently assume the kernel working directory is `D:\IMS\Data Mining Project\notebooks`, including the drafts stored under `notebooks/aitest/`.

Check the kernel working directory before running. If VS Code starts a draft kernel in `notebooks/aitest/`, its current `../data/` and `../outputs/` paths resolve incorrectly. Configure execution from `notebooks/` or adapt those paths before a fresh run. The relocated notebooks have not been validated in the selected VS Code kernel.

Use this execution sequence for the experimental pipeline.

1. Run `GroupXX_DMI_2627_Preprocessing.ipynb` from a fresh kernel.
2. Confirm `outputs/student_data_preprocessed.csv` is generated.
3. Run `GroupXX_DMI_2627_Modelling.ipynb` from a fresh kernel.
4. Review results and methodological assumptions before selecting the final solution.

The raw input is `data/raw/student_data.csv`. From the documented notebook working directory, its relative path is `../data/raw/student_data.csv`. Preserve the literal education category `None` when loading by using `keep_default_na=False` and `na_values=['']`.

The CSV has 649 rows and 34 imported columns, including an exported row index. Excluding that index leaves 33 analytical features. The preprocessing draft excludes family size and exports 32 features with a separate source row identifier.

## Preprocessing decisions

- Missing `failures` and `absences` become zero under the user-confirmed assumption that blanks represent zero occurrences. Source confirmation remains pending.
- Missing Yes/No responses become `Unknown`. At least one such response is missing for 140 students, representing 21.57% of rows. A separate mode-filled scenario supports later comparisons.
- Recorded grades, including zero grades, are retained in the standalone preprocessing draft.
- Family-size exclusion, education mode filling, grouped time medians and rating medians are documented draft choices requiring review.

See [decision memory](memory/decisions.md), [the data audit](memory/data-audit.md), and the current notebook explanations. The earlier reference notebook contains superseded or conflicting treatments.

## Models and current findings

The modelling draft compares K-means and Ward cuts at 2-5 groups, a DBSCAN neighborhood-parameter grid, and 3x3, 4x4 and 5x5 SOM maps. It evaluates candidate separation, sizes, original-unit profiles, initialization sensitivity, and Unknown-versus-mode sensitivity. RFM applicability is explained because the current dataset lacks dated events and a suitable value measure.

The working two-group K-means baseline has silhouette approximately 0.083 and strongly reflects school membership. The selected DBSCAN candidate has groups of 486 and 5 students, plus 158 noise observations. The provisional 4x4 SOM has topographic error approximately 0.55. These are exploratory findings. Final educational profiles and model selection require further validation.

## Generated outputs

| Location | Contents and use |
| --- | --- |
| `outputs/student_data_preprocessed.csv` | Prepared input consumed by the modelling notebook. Recreated by preprocessing. |
| `outputs/modelling/` | Candidate evaluation tables, exploratory assignments, sensitivity results and validation figures. |
| `outputs/henrique_school_profiles/` | Retained K-means k=5 and companion k=2 labels with `student_row_id` and school, plus a JSON settings record. Recreated by `notebooks/clustering/henrique_school_differences.ipynb`. |
| [Final report PDF](outputs/reports/GroupXX_DMI_2627_Final_Report.pdf) | Nine-page analytical report with profiles, interventions, practical support framework and limitations. Group details and final validation remain outstanding. |
| [Model-selection review PDF](outputs/reports/model_selection_review.pdf) | Detailed review of candidate solutions and required follow-up checks. |
| `outputs/reports/*preview/` | Rendered page images used for PDF layout checks. |
| `outputs/graphify-runtime/` | Isolated Graphify environment, approximately 168 MB at inspection. |
| `outputs/modelling-runtime/` | Isolated modelling/PDF environment, approximately 199 MB at inspection. |
| [graphify-out/graph.html](graphify-out/graph.html) | Interactive project knowledge graph. Loads its visualization library from the internet. |
| [graphify-out/GRAPH_REPORT.md](graphify-out/GRAPH_REPORT.md) | Knowledge-graph audit report. The graph reflects the 13 November source snapshot and can be stale after edits or moves. |

The runtime folders contain installed third-party packages. They support assistant execution and can be recreated when needed. Keep runtime environments outside coursework submission bundles. Generated data, notebook outputs and graph content require review before public sharing.

## Environment and validation

The recorded user notebook environment used Python 3.14.10 and pandas 3.1.1. The experimental modelling run recorded NumPy 2.5.4, scikit-learn 1.9.1, SciPy 1.18.1, Matplotlib 3.11.2, Seaborn 0.13.2 and MiniSom 2.3.6. Preprocessing needs pandas. Modelling additionally uses NumPy, scikit-learn, SciPy, Matplotlib, Seaborn and MiniSom. PDF generation used ReportLab and PyMuPDF in the isolated runtime.

On 14 November, the standalone preprocessing draft passed all 13 code cells in a fresh assistant IPython namespace. Checks covered row alignment, preserved observations, completeness, raw-data integrity and CSV export/reload. The modelling draft passed all 19 code cells with saved outputs, and its four generated figures were visually inspected. Both PDFs were rendered and visually checked.

These checks precede the notebooks' relocation to `notebooks/aitest/`. A fresh top-to-bottom run in the selected VS Code kernel remains pending. The project has no consolidated dependency manifest or verified automated analysis test suite. An interactive dashboard has yet to be implemented.

### Henrique school-comparison SOM environment (2 December 2026)

The user approved installing MiniSom 2.3.6 in `C:/Users/alver/anaconda3/python.exe` (Python 3.13.5, NumPy 2.1.3, pandas 2.2.3, SciPy 1.15.3, scikit-learn 1.6.1), using `python -m pip install --no-deps MiniSom` through that exact interpreter. No existing dependency was downgraded. Henrique's notebook adapts the class SOMPY batch example to MiniSom online training and retains the existing feature preparation.

A separate fresh Jupyter kernel using this Anaconda interpreter passed all 22 code cells in `notebooks/clustering/henrique_school_differences.ipynb`, from `notebooks/clustering/`, with outputs saved. This does not restart or control the open VS Code kernel. SOM training completed; final segmentation, school overlays and sensitivity checks remain pending. The kernel reported an unavailable writable IPython history database; execution and notebook output saving nevertheless completed successfully.

On 2026-12-10 `notebooks/clustering/henrique_school_differences.ipynb` was completed (stability, sensitivity, final selection, profiles, export) and passed all 50 code cells in a fresh kernel using Python 3.14.10 from `notebooks/clustering/`, executed with jupyter_client outside VS Code. It runs from the project root, `notebooks/` or `notebooks/clustering/`. The unexecuted FCM draft is archived at `notebooks/clustering/archive/henrique_fcm_unexecuted.ipynb`.

Two experimental notebooks test whether any cluster can contain students from only one school: `notebooks/aitest/school_pure_clusters_all_students.ipynb` and `notebooks/aitest/school_pure_clusters_within_school.ipynb`. Both run from the project root, `notebooks/` or `notebooks/aitest/`, need MiniSom and kmodes (0.12.2, installed with `pip --user` on 2026-12-10), and passed fresh-kernel runs with Python 3.14.10 outside VS Code.

## Workspace helper

From the project root, run the read-only standard-library check with the following command.

```powershell
python scripts/check_workspace.py
```

On 15 November 2026, it reported missing historical paths and a broken memory link. It still expects `data/raw/private/student_data.csv`, both old `datamining1.ipynb` locations and an old ignore entry. `memory/course-baseline.md` also links to an absent `prior-experiments.md`. The helper needs reconciliation with the current layout before a clean result is meaningful.

For terminal interpreter identification, use `python --version`. The VS Code notebook kernel may use a different interpreter.

## Folder responsibilities

| Folder | Purpose |
| --- | --- |
| `data/raw/` | Supplied immutable CSV input. |
| `notebooks/` | Working analysis notebooks and experimental/reference subfolders. |
| `docs/` | Project brief and local reference documents. |
| `memory/` | Decisions, verified findings and course coding references. |
| `labs/` | Supplied course notebooks and PDFs. |
| `scripts/` | Workspace maintenance and validation helpers. |
| `src/`, `tests/`, `skills/` | Reserved for reusable implementation, checks and project-specific skills. |
| `outputs/` | Regenerable datasets, results, reports and isolated runtimes. |
| `graphify-out/` | Generated project knowledge graph, cache and audit files. |

## Version control and submission

Git is initialized. At inspection, `data/raw/student_data.csv` is tracked. Current ignore rules exclude `outputs/`, `labs/`, private reference documents, environment files and common generated files. Raw data and `graphify-out/` have no matching ignore rule. Ignore rules do not remove files already tracked or erase history.

Confirm redistribution permissions before making the repository public. Saved notebook outputs can expose individual student records and local computer paths. A previous local screening found no recognizable private info in the patterns checked, which provides limited screening evidence rather than a guarantee.

The assignment requires an executed notebook or notebook ZIP with the final group identifier and member information. This PDF report supplements the notebook deliverable. Include required data or clear loading instructions, record dependencies and assumptions, and complete final validation and the chosen practical outcome before submission.
