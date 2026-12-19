# Project plan

Updated 19 December 2026. This is the single active plan: progress, remaining work and the next step. Repeated updates and superseded task states have been removed. The [previous full log](memory/plan-history-before-2026-12-18.md) is historical, not another active plan. Methodological choices and their reasons belong in [decisions.md](memory/decisions.md).

## Milestones completed

### 10–12 November — Establish the project and working approach

Reviewed the assignment, supplied data, reference notebooks and class examples. Created the project brief, operating instructions, workspace structure and course coding references. Started guided Python work and separated exploration from preprocessing. Historical setup checks established preservation at that time; they do not certify today's layout or selected kernel.

### 11–17 November — Develop exploration and preprocessing

Investigated missingness, duplicate records, family variables, durations, ratings and grades. Implemented the agreed missing-value treatments and preservation checks in working notebooks. Created separate family-size retention/correction variants after professor feedback. The numerical correction remained provisional; current treatment and approval distinctions are recorded in decisions.md. These earlier notebook paths and validation runs are historical.

### 2–10 December — Compare clustering approaches

Expanded course guidance and explored K-Means, hierarchical, density, soft and SOM methods in the school-comparison work. Added model comparisons, stability/sensitivity checks, profiles and school prevalence. Kept school-purity investigations as separate experiments. Intermediate model settings, dependencies and pending experiments do not become requirements for the current final notebooks.

### 15–17 December — Consolidate the clustering storyline

Simplified code for readability and compared focused perspectives, feature sets and group counts. Developed the Background, Support and Habits storyline, then renamed Support to Access. Built supplementary method-comparison and separate-school notebooks. Earlier broad school/Family models and intermediate combinations were superseded by the current three-perspective solution; their detailed results are not current tasks.

### 18 December — Adopt the final sequence and build exploration

Confirmed the revamped notebooks in `notebooks/final/`, with `student_data_clean.csv` separating the new workflow from the older prepared dataset. Condensed the decision history. Built 02 at the user's request using the agreed index and course patterns: 22 Markdown cells, 16 code cells, all 33 features, two association heatmaps and thematic comparisons.

All 16 exploration code cells passed in a fresh local Python 3.14.10 Jupyter kernel outside VS Code, with tables and six figures saved. Checked feature coverage, unknown handling, matrix symmetry, denominators, syntax and links; visually reviewed all six figures. Preserved 01, 03 and both raw/clean CSV hashes. Subsequently, at the user's request, added one conclusion Markdown cell after every analysis block, rewrote the five existing conclusions and final synthesis, and verified all code cells and saved outputs were unchanged. 02 now has 33 Markdown and 16 code cells. Source mapping, package versions and limitations are in the [exploration validation note](memory/exploration-2026-12-18.md).

## Current workflow and status

| Step | File | Current status |
|---|---|---|
| 1. Preprocess | [01_data_preprocessing.ipynb](notebooks/final/01_data_preprocessing.ipynb) | Implemented; exports `data/processed/student_data_clean.csv`. Current file has 33 code cells with saved execution counts and no saved errors. A fresh run of this final version was not performed during the exploration task. |
| 2. Explore | [02_data_exploration.ipynb](notebooks/final/02_data_exploration.ipynb) | Built and independently executed: 18/18 code cells passed after separating Age and sex from Failures; outputs saved. User review and selected VS Code kernel run remain pending. |
| 3. Cluster | [03_final_clustering.ipynb](notebooks/final/03_final_clustering.ipynb) | Implemented Background/Access/Habits with 3/4/4 groups. Current file has 36 code cells with saved execution counts and no saved errors. Some narrative claims need reconciliation; fresh validation of the final sequence remains pending. |
| 3. Clustering analysis | [03_clustering_analysis.ipynb](notebooks/final/03_clustering_analysis.ipynb) | Revised at user request: 87 cells, Cao, A1–A4, naming conclusions, no density sections or local-versus-pooled fits. Exact selected matrices/memberships and 3/4/4 counts preserved. All 37 code cells passed in a full fresh local kernel; 14 figures reviewed and outputs saved. Selected VS Code kernel validation pending. |
| 4. Interpret | [04_interpretation.ipynb](notebooks/final/04_interpretation.ipynb) | Analysis before the dashboard (cluster profiles and key indicators): profile meaning with 02 findings, Access × Habits combinations, support decision framework, B3 versus a failures flag, and per-profile indicator tables. 42 cells/16 code. Profiles verified identical to 03_clustering_analysis for all 649 students; all 16 code cells passed in a fresh local kernel; outputs saved. Selected VS Code kernel validation pending. |

Run 01 with the working directory at `notebooks/final/`. Both 02 and 03 locate the clean CSV from a folder inside the project. The clean CSV is not supplied on GitHub, so it must be generated first. When subsequently working on supplementary clustering notebooks, switch their input to this new file too; a repository-wide migration has not been completed.

Saved outputs are evidence of saved execution, not proof that the current source reproduces them. Earlier assistant runs do not validate the currently selected VS Code kernel.

## Remaining work

- [ ] Review 02 with the user, starting with the correlation/association cells, unknown handling and denominators; confirm the code and interpretations are understood.
- [ ] Review the new clustering-analysis draft for adoption. Its methodological summaries omit unsupported early-contact/G2 claims and now include executed occupation sensitivity. If the original 03 is retained for submission, reconcile its claims there. Build the later 04 interpretation notebook separately when requested.
- [ ] Resolve the consequential assumptions still open in decisions.md, particularly the family-size correction and data-collection timing. Record unconfirmed blank-count meanings and any relevant sensitivity limitations explicitly.
- [ ] Confirm the selected VS Code kernel and versions, then run 01, 02 and 03 from fresh kernels in sequence. Check regenerated input, row identity, preservation, outputs and plots; save the results and execution instructions. No dependency changes are implied.
- [ ] Agree the dashboard's practical question, scope and technology, implement the approved design and check agreement with the final notebook results.
- [ ] Prepare the final submission: group number, names/student numbers, required input instructions, sources, package versions, concise tables/figures and a reproducible notebook bundle. Confirm that superseded notebooks and runtime folders are excluded from the delivery package.
- [ ] Prepare the maximum 10-minute presentation and technical defence; confirm the defence date and presentation-material deadline. The brief records the project deadline as 21 December 2026 at 18:00; confirm any instructor updates before delivery.

## Next step

The six approved structural changes are complete in `03_clustering_analysis.ipynb`.
Review the three naming-conclusion cells, especially the limitations of retained
Access/Habits names, and the difference between 100-repeat primary stability and
20-resample K-Prototypes stability. Final features, memberships and counts 3/4/4
are preserved; four Habits groups remain a descriptive choice rather than a stability
optimum. Then review 04_interpretation with the group and run 01–04 in the selected VS Code kernel. [Current execution evidence](memory/clustering-analysis-2026-12-19.md).

## Completion standard

The project is ready when the final sequence reproduces its results in the documented environment, the group can explain its code and decisions, the dashboard agrees with the analysis, and submission/presentation requirements are met. Preserve raw data and supplied references. Existing authorisations do not automatically permit new installations, commits, publication or submission.
