# Submission audit — GitHub main

**Audit date:** 10 December 2026  
**Repository:** HenriqueReduto/Data-Mining-Project  
**Audited branch:** GitHub `main` only  
**Full commit:** `5cfdd47612f8fbf51d682bfae648ed25f11e2791`  
**Verified checkout:** `D:\IMS\01 Data Mining\Data Mining Project`  
**Scope:** Committed files only. Other branches, PR-only work, uncommitted changes and ignored local deliverables were excluded.

## Readiness verdict

**Not ready for submission.** The repository contains substantial, reproducible analysis, but main does not yet identify a complete final submission. Principal blockers are an unresolved final modelling choice, incomplete execution of the individual modelling notebooks, missing group identification, and no clearly developed Knowledge in Action deliverable or presentation sequence.

This is a dated audit of the pinned commit, not a statement about later changes. The audit was read-only. This Markdown file was subsequently saved at Henrique's explicit request; that documentation write does not mean any audit fixes were implemented.

## Scope and official sources

GitHub main was checked before reviewing and again at the end. Both checks returned `5cfdd47612f8fbf51d682bfae648ed25f11e2791`, matching the clean local checkout. An archive of this exact commit supplied the review and execution inputs: 135 tracked files, including 15 notebooks.

[Audited commit](https://github.com/HenriqueReduto/Data-Mining-Project/commit/5cfdd47612f8fbf51d682bfae648ed25f11e2791)

The supplied ChatGPT Library link was inaccessible. All 12 pages of the local official brief were read instead:

- Source: `docs/references/private/Project_DMI_2026_2027.pdf` in the verified checkout.
- SHA-256: `83f1d91f645d4d46930ad43f98df69a6c7a7d620ae95fd79560dd07d306a2796`.
- Page references below mean physical PDF pages.
- This official PDF was used as an external course source; it is not tracked on the audited main branch.
- No additional official project clarification was verified. Repository summaries and remembered conversations were not treated as official requirements.

## Criterion-by-criterion assessment

| Status | Official requirement | Evidence on audited main | Required fix |
| --- | --- | --- | --- |
| Met | Explain educational problem and objectives — pp. 2–3, sections 1–2 | Educational questions appear throughout EDA, Henrique and Alvaro notebooks. | Consolidate into the final opening narrative. |
| Met | Understand population, distributions, inconsistencies and relationships — p. 3, section 2.1; p. 9, section 5.3 | EDA covers missingness, duplicates, distributions, correlations, family combinations and zero grades. | Retain one authoritative version and remove editing markers. |
| Partial | Justify preprocessing and variable treatment — p. 3, section 2.2; p. 9, section 5.2 | Detailed treatments and preservation checks; several interpretations remain assumptions. | Resolve or qualify family-size claims and evaluate consequential imputation sensitivity. |
| Partial | Justify selected features, scaling and transformations — p. 3, section 2.3; p. 9, section 5.2 | Henrique and Alvaro explain different representations; feature proposal conflicts with implementation. | Identify adopted configurations and update documentation. |
| Met | Compare appropriate algorithms or parameters — p. 3, section 2.3; p. 9, section 5.4 | K-means, Ward, density methods and SOM experiments; Henrique also includes GMM and unfinished FCM. | Select useful comparisons for delivery; additional algorithms are not inherently required. |
| Partial | Explain final cluster count and educational meaning — p. 3, section 2.3 | Henrique has a provisional five-cluster candidate; Alvaro selects four with reservations. | State the final project solution or justify complementary segmentations. |
| Partial | Assess stability, distinctness and robustness — p. 3, section 2.3; p. 9, section 5.4 | Alvaro has bootstrap checks; Henrique leaves stability and sensitivity outstanding. | Correct agreement interpretation and validate the adopted pipeline, including preparation. |
| Partial | Describe and name final clusters with evidence — p. 4, section 2.4; p. 10, section 5.5 | Alvaro has named profiles and statistics; Henrique has provisional descriptions. | Tie names to a specific model, feature set and membership version. |
| Partial | Realistic, proportionate educational strategies — pp. 2, 4 and 10 | Alvaro has a support table and association caveats. | Remove unsupported behavioural implications and qualify recommendations. |
| Partial | Additional practical outcome with clear objective and technical correctness — p. 4, section 2.5; p. 10 | Intervention suggestions exist; no clearly developed coordinator tool/framework is identified. | Complete and demonstrate the chosen practical outcome. A dashboard is only a suggested format. |
| Partial | All cells already executed; beginning-to-end execution — p. 7, section 4; pp. 9, 12 | Several notebooks run; four preprocessing cells and Henrique's FCM cells lack saved execution. | Run selected delivery notebooks completely and save outputs. |
| Partial | Relative paths or clear instructions; required files, versions and assumptions — pp. 7, 12 | Inputs tracked; some working-directory instructions work, others contradict code; dependencies incomplete. | Supply tested run order and compatible environment specification. |
| Partial | Distinguish final code from exploratory/discarded alternatives — pp. 7, 9 | aitest is experimental, but no final package is designated. | Identify final notebooks and exclude/archive superseded alternatives from delivery. |
| Missing | Correct submission name; opening Markdown with all members' names and student numbers — pp. 7–8 | No final GroupXX_DMI_2627 notebook/ZIP; placeholders or individual names remain. | Insert actual group number, full names and student numbers. |
| Missing | Maximum ten-minute exposure covering prescribed story — p. 7, section 4 | No presentation file or selected notebook-based presentation sequence on main. | Prepare exposure and reproduce its figures. Slides are not mandatory. |
| Partial | Cite external material — p. 12 | Henrique and archived experiments include API references; coverage uneven. | Cite adopted external implementations and validation procedures, including SOMPY patches. |
| Unverified | Presentation deadline, actual hand-in and mandatory in-person defence — pp. 8, 11 | Repository cannot establish submission, booking, attendance or member understanding. | Confirm through the official course system. |

### Mandatory requirements versus recommendations

The brief requires a practical outcome, but does not require a dashboard specifically, deployment, a PDF report, PowerPoint or every algorithm covered in class. It encourages originality and justified feature engineering. A dependency manifest is a recommended implementation of the mandatory version/reproducibility documentation.

The official rubric contains a discrepancy: p. 8 assigns the exposure 5% / 1 point, while p. 10 labels it 2 points. No official correction was verified.

## Inventory on main

| Area | Committed artefacts and status |
| --- | --- |
| Inputs | data/raw/student_data.csv: 649 records, 34 imported columns including exported index. |
| Shared prepared data | data/processed/student_data_preprocessed.csv: 649 records, 33 features plus row identifier in CSV. |
| Main exploration/preparation | notebooks/data_exploration.ipynb; notebooks/01 data_exploration.ipynb; notebooks/data_preprocessing.ipynb; notebooks/data_inconsistencies.ipynb; notebooks/feature_checks.ipynb. |
| Individual modelling | Henrique's substantial exploratory notebook; Alvaro's habits analysis with selected model; Stan and Yassir remain starters. All are in notebooks/clustering/. |
| General starter | notebooks/clustering.ipynb loads data but contains no fitted final solution. |
| Experimental alternatives | Four notebooks in notebooks/aitest/: a separate preprocessing/modelling pipeline and two family-size scenarios. |
| Historical reference | notebooks/reference/GroupXX_DMI_2627_EDA.ipynb contains a confirmed execution error. |
| Scripts | scripts/check_workspace.py; scripts/create_famsize_variants.py; scripts/validate_famsize_variants.py. No consolidated final-workflow runner. |
| Documentation | README.md, PLAN.md, docs/project-brief.md, docs/feature_roles_proposal.md, decision/course/audit memory. Some descriptions stale. |
| Dashboard | No dashboard application or reproducible dashboard source. graphify-out/graph.html is a project knowledge graph, not the educational dashboard. |
| Reports/presentation/package | No tracked PDF, presentation or submission ZIP. README links to locally generated PDFs do not make those PDFs available on main. |

### Intended flow and disconnected steps

Current shared flow:

`raw CSV → data_preprocessing.ipynb → prepared CSV → individual modelling`

Other steps branch away without feeding this flow:

- data_inconsistencies.ipynb changes four travel times in memory only.
- feature_checks.ipynb creates transformed features in memory only.
- The archived experimental pipeline independently creates a different 32-feature dataset under outputs/.

See [preprocessing][prep], [inconsistencies][inconsistencies], [feature checks][checks] and [archived preprocessing][oldprep].

## Execution evidence

The pinned commit was exported into a temporary directory. Notebook code and file operations were inspected before execution. Code cells were executed in fresh, separate Python/IPython processes. This was not a Jupyter-kernel or VS Code validation. Plotting used a noninteractive backend; not every resulting figure was visually inspected.

No packages were installed. No checkout files, Git metadata or remote files were changed during the audit. The checkout remained clean. The raw CSV hash was unchanged:

`9cf24e9f0bd0022661c53c3280f639c4c7f3d9598d5d9944b90011565df9a7db`

### Runtime

| Component | Version |
| --- | --- |
| Python | 3.14.10 |
| pandas | 3.1.1 |
| NumPy | 2.5.4 |
| scikit-learn | 1.9.1 |
| SciPy | 1.18.1 |
| Matplotlib | 3.11.2 |
| Seaborn | 0.13.2 |
| IPython | 9.18.1 |
| MiniSom | 2.3.6 |

All cell references are one-based, including Markdown cells.

| Notebook/check | Execution result |
| --- | --- |
| data_exploration.ipynb | All 36 code cells passed. |
| 01 data_exploration.ipynb | All 36 code cells passed; saved state nevertheless has an unexecuted cell. |
| data_preprocessing.ipynb | All 37 code cells passed. Regenerated data matched committed prepared CSV in every value. |
| data_inconsistencies.ipynb | All 20 code cells passed. Four travel-time replacements remain unexported. |
| feature_checks.ipynb | All 12 code cells passed. |
| henrique_school_differences.ipynb | 34 code cells passed through GMM comparison; stopped at cell 84, missing scikit-fuzzy. FCM not executed. |
| alvaro_habits_performance.ipynb | First 9 code cells passed; stopped at cell 12, missing sompy. |
| Alvaro selected diagnostics | Separately executed 20 selected cells, supplying the ARI import normally reached later. K-means profiles and bootstrap statistics reproduced. Not a complete notebook run; SOM-dependent results inspection-only. |
| stan_family_context.ipynb | Failed cell 5 from its own folder; loader ascends only one directory. Analytical starter. |
| yassir_school_impact.ipynb | Failed cell 5 from its own folder; loader ascends only one directory. Analytical starter. |
| Archived preprocessing and modelling | Failed from aitest/ folder; 13/13 and 19/19 code cells passed from documented notebooks/ working directory. |
| Both family-size scenarios | Failed from their own folder; 43/43 and 34/34 code cells passed from documented notebooks/ working directory. |
| Historical reference EDA | From documented working directory, cell 5 fails with NameError: data is not defined. |
| clustering.ipynb | All 3 code cells passed; remains starter. |
| Syntax | All 400 code cells across 15 notebooks compiled successfully. |
| Workspace checker | Exited 1; obsolete paths and broken links. Not a reliable submission gate. |

The notebook generator and supplied family-size validator were not executed because they rewrite notebook files. No dashboard, presentation or submission package was tested because none exists on the audited tree.

For the selected Alvaro diagnostic run, notebook cells 1, 2, 3, 4, 5, 6, 8, 9, 10, 24, 25, 26, 27, 30, 31, 32, 33, 35, 36 and 37 were executed with an explicit adjusted_rand_score import in the diagnostic harness. No claim is made that this bypass constitutes a complete notebook execution.

## What works well

- Shared preprocessing is reproducible: all 649 rows preserved, no remaining nulls, and committed prepared data reconstructed exactly.
- Raw missingness remains inspectable. Literal education None stays distinct from blanks.
- Duplicate checking excludes the exported index. Zero exact duplicate student records independently confirmed.
- Henrique handles denominators carefully. School percentages use school populations; density-method tables retain noise in school denominators.
- Henrique warns that grades used in fitting do not independently validate clusters.
- Alvaro examines bootstrap stability rather than silhouette alone; weaknesses of the detailed solution are visible.
- Good methodological cautions cover activity-encoding sensitivity, arbitrary cluster numbering, soft-membership versus student-count distinctions, and RFM limitations for static student data.

## Confirmed errors, inconsistencies and required repairs

### 1. No authoritative final analysis

Henrique describes K-means k=5 as provisional and leaves validation outstanding. Alvaro declares habits K-means k=4 final. Stan and Yassir have not implemented their analyses. The archived all-feature model is separate.

**Impact:** a marker cannot identify which results, profiles and recommendations constitute the group's answer.

**Fix:** designate the final notebook set and explain whether one segmentation or several distinct perspectives are adopted. Four individual analyses are not an official requirement.

**Verify:** the opening submission section identifies each adopted model, inputs, population, settings and associated conclusions.

Evidence: [Henrique, cells 2, 29, 39][henrique]; [Alvaro, cell 28][alvaro].

### 2. Different notebooks describe different partitions

| Analysis | Representation | Result |
| --- | --- | --- |
| Henrique | Six numerical variables including G3 plus three activity indicators; 9 encoded columns | Working K-means k=5, silhouette 0.2513; sizes 61, 16, 80, 394, 98. |
| Alvaro | Six habits variables; capped study time, logged absences, mode-filled binary activities | Selected K-means k=4, silhouette about 0.179; sizes 232, 155, 166, 96. |
| Archived experiment | Broad all-feature representation including school; 70 encoded columns | K-means k=2, silhouette 0.0830. |

Audit comparison of Henrique's five-cluster and Alvaro's four-cluster memberships on matching row identifiers gave ARI 0.1545. Similarly named high-study groups overlap but are not interchangeable. This is a comparison of different perspectives, not an expectation that they should agree.

**Impact:** transferring cluster IDs, names, intervention counts or silhouette rankings across notebooks misrepresents evidence.

**Fix:** use model-specific identifiers and profiles. Compare algorithms on identical representations when claiming an algorithm improvement.

**Verify:** join assignments by student_row_id, show contingency tables/ARI, and regenerate each profile from its own assignments.

Evidence: [Henrique, cells 14–38][henrique]; [Alvaro, cells 3–10][alvaro]; [archived modelling, cells 9–13][oldmodel].

### 3. Alvaro's agreement percentage is mislabelled

Cells 8, 18 and 20 calculate `ct.max(axis=1).sum() / len(df)`. Multiple K-means clusters can choose the same Ward cluster, so this is many-to-one matching.

| Comparison | Reported many-to-one value | Maximum one-to-one matching |
| --- | --- | --- |
| K-means versus Ward, k=4 | 78.9% | 74.3% |
| K-means versus Ward, k=3 | 69.3% | 55.5% |

ARI for the k=4 comparison is approximately 0.524.

**Impact:** claims that these percentages identify students in the same group, and the corresponding k=4 justification, are overstated.

**Fix:** call the current statistic directional purity or replace it with optimal one-to-one matching. Prefer ARI for label-independent partition agreement. ARI does not establish accuracy or resampling stability.

**Verify:** recalculate from the displayed contingency tables and update conclusions.

Evidence: [Alvaro, cells 8–11, 18–23][alvaro]; [official ARI documentation](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.adjusted_rand_score.html).

### 4. Selected habits solution is materially less stable

The bootstrap calculations reproduced:

- k=3 mean ARI: 0.895.
- k=4 mean ARI: 0.690.
- Highly studious mean best Jaccard: approximately 0.615.

The procedure keeps full-data preprocessing/scaling fixed and counts duplicated bootstrap positions. It measures conditional stability, not robustness of the complete preparation pipeline.

**Impact:** stable across methods is too strong, especially for the high-study group used to justify an extra cluster.

**Fix:** adopt the more stable simpler solution, or justify the detailed solution explicitly as exploratory. Evaluate preprocessing sensitivity; distinguish algorithm agreement from resampling stability.

**Verify:** report stability distributions and evaluate memberships using clearly defined student identifiers and reference populations.

Evidence: [Alvaro, cells 19, 24–28][alvaro].

### 5. Grade comparisons and model selection need separation

Henrique uses G3 and failures to construct groups. Differences in those variables are descriptive consequences of segmentation. Alvaro excludes grades from fitting but uses the larger G3 spread to favour k=4.

**Impact:** Alvaro's grade contrast remains informative exploratory evidence but is not wholly independent confirmation after being used to choose the solution.

**Fix:** state this distinction explicitly. Do not present either analysis as showing habits or schools cause academic outcomes.

**Verify:** document variables influencing feature selection, parameter selection and interpretation. A conventional train/test split is not itself mandated by the brief.

Evidence: [Henrique, cell 29][henrique]; [Alvaro, cell 11][alvaro].

### 6. Preprocessing assumptions influence school findings

Shared preparation fills 551 missing failure counts and 260 missing absence counts with zero, uses school-specific study medians and school/residence-specific travel medians, and fills one missing school as GP.

School is consequently used indirectly during preparation even when excluded from clustering features. All 15 students with G3=0 had missing raw absences; 14 attend MS. This confirms an interaction, not the cause of the missingness or zero grades.

**Impact:** school-profile differences can partly reflect preparation rules and uncertain zero interpretations.

**Fix:** preserve the agreed zero-fill baseline transparently and evaluate appropriate sensitivity scenarios. Compare global versus school-conditioned time filling and exclude the unknown-school student from a school-comparison sensitivity check.

**Verify:** publish changes in assignments, sizes and within-school percentages. These checks were not already completed for Henrique's adopted candidate.

Evidence: [preprocessing, cells 10–31, 70–76][prep].

### 7. Family-size corrections have unsupported certainty

The official dictionary says Number of people in the family on p. 5. It does not specify whether the student is excluded. Preprocessing says exclusion implies a minimum of one and zero is impossible because every student has a guardian. Guardianship does not establish co-residence.

**Impact:** 60 family sizes—57 zeros and three blanks—are replaced under an interpretation not verified in the official brief.

**Fix:** cite a verifiable clarification or label the interpretation provisional. Distinguish questionable values from confirmed errors.

**Verify:** retain original values and a correction audit; compare any family-based findings under plausible alternatives. Current Henrique and Alvaro models do not use family size directly.

Evidence: [preprocessing, cells 60–69][prep].

### 8. Proposed treatments do not consistently reach model inputs

The inconsistencies notebook replaces four zero travel times but exports nothing. Henrique loads the unchanged shared prepared CSV. Feature checks creates capped/logged columns without exporting them. Alvaro independently implements those transformations; Henrique intentionally retains original values. The feature proposal describes zero family sizes as set to one, unlike current parental-status median filling.

**Impact:** statements that values were treated are ambiguous across the repository.

**Fix:** distinguish diagnostics from adopted preparation. Specify exact input datasets and transformations per final notebook.

**Verify:** trace the four travel-time row identifiers and transformation parameters into the final matrix; reconcile proposal and implementation.

Evidence: [inconsistencies, cells 48–54][inconsistencies]; [feature checks, cell 23][checks]; [feature proposal][proposal].

### 9. Interpretation errors

- Alvaro treats negative GMM BIC as evidence of erratic results. BIC can legitimately be negative for continuous-density models; its sign is not a failure test.
- About twice the alcohol treats an ordinal-rating sum as a measured quantity. A rating sum of six is not evidence of twice the consumption of a sum of three.
- Low SOM topographic error does not prove the entire map is not folded.

**Impact:** the text overstates what metrics and ordinal measurements establish.

**Fix:** discuss relative BIC, convergence, covariance behaviour and Gaussian assumptions; say higher combined alcohol ratings; qualify the topology claim.

**Verify:** revise explanations without changing numerical results unless a new diagnostic warrants it.

Evidence: [Alvaro, cells 14, 27–28, 34][alvaro]; [official GMM guidance](https://scikit-learn.org/stable/modules/mixture.html).

### 10. Activity imputation changes profile-label meaning

Alvaro replaces 31 Unknown activity responses with the mode before fitting and profiling. In Quiet and less involved, 18 of 232 activity answers were originally unknown.

**Impact:** not every member is a known non-participant. Quiet, balanced and no action needed go beyond measured evidence.

**Fix:** retain original responses alongside model encoding. Use observational names and describe optional support rather than inferred personality or absence of need.

**Verify:** display observed yes/no/unknown counts within final clusters.

Evidence: [Alvaro, cells 3, 30–38][alvaro].

### 11. Saved outputs and documentation need consolidation

- Four preprocessing code cells have no saved execution count despite later saved results.
- Five FCM code cells in Henrique are unexecuted.
- Reference EDA loads df but prints data.shape.
- Henrique references a five-feature baseline notebook and comparison JSON absent from main.
- README describes older preprocessing and results.
- EDA retains Final exploration conclusion (REMOVE).
- Low missingness overlap is used too strongly to justify independent filling; it does not establish a missingness mechanism.
- Workspace checker expects obsolete files and folders.

**Impact:** saved successful outputs cannot prove current source was executed coherently.

**Fix:** select final source, clear and rerun it, save outputs and update documentation against that run.

**Verify:** execute from a clean extracted package without historical outputs available.

Evidence: [README][readme]; [EDA, cell 92][eda]; [preprocessing][prep]; [Henrique][henrique]; [reference EDA, cell 5][reference].

## Prioritised fix list

### Submission blockers

1. Identify the final notebook set and modelling decision; separate exploratory alternatives.
2. Make that set run completely in one documented environment, including retained SOM/FCM dependencies; save outputs.
3. Correct agreement and validation claims, especially evidence supporting habits k=4.
4. Complete a clearly defined Knowledge in Action outcome. A concise evidence-backed coordinator framework could satisfy the brief; a dashboard is not compulsory.
5. Add actual group identification and correct package naming.
6. Prepare the ten-minute exposure with figures generated by final notebooks.

### Important fixes

- Reconcile preprocessing, feature-role documentation and model inputs.
- Evaluate adopted-solution sensitivity to imputation, activity encoding and extreme values.
- Qualify family-size and zero-grade interpretations.
- Preserve observed responses for profiling after model-specific imputation.
- Use model-specific labels and consistent percentage denominators.
- Document external sources, versions and exact run instructions.

### Optional improvements

- Exclude stale graph caches and irrelevant experimental material from hand-in.
- Replace workspace checker with a focused submission check.
- Add uncertainty intervals or repeated-sample profile summaries.
- Improve visual consistency and remove encoding artefacts such as question marks in headings.

Adding more algorithms is lower priority than completing and defending existing work.

## Proposed submission inventory and run order

Under p. 7, submit one notebook or a ZIP of notebooks named with the actual group number. Proposed organisation:

| Proposed item | Purpose |
| --- | --- |
| GroupNN_DMI_2627.zip | Officially named submission container; replace NN with actual group number. |
| 01_Data_Understanding.ipynb | Consolidated EDA, population and limitations. |
| 02_Preprocessing.ipynb | Authoritative preparation, preservation checks and export. |
| 03_Student_Segmentation.ipynb | Adopted comparisons, selection, stability, profiles and conclusions. |
| 04_Knowledge_in_Action.ipynb or supporting application | Demonstrated practical outcome linked to selected profiles. |
| Required data files | Raw input and essential assets, subject to course distribution rules. |
| Loading/environment instructions | Exact package versions, working directories, assumptions and expected outputs. |
| Presentation materials or selected notebook sequence | Required exposure content; no particular presentation format compulsory. |

These internal filenames are proposed organisation, not additional official naming rules.

### Final run order

1. Extract package into a new location and start documented environment.
2. Run EDA from raw data.
3. Run preprocessing; verify exported data and identifiers.
4. Run adopted segmentation from that export.
5. Generate model-specific profiles, school comparisons and presentation figures.
6. Run practical component against the same results.
7. Save all executed notebooks and perform a final clean-package run.

The official brief states 21 December, 18:00 for the project and two days before defence for presentation materials. It does not provide the defence date. No repository artefact establishes submission, defence booking or preparation for the mandatory in-person defence.

## Commit-pinned evidence

[eda]: https://github.com/HenriqueReduto/Data-Mining-Project/blob/5cfdd47612f8fbf51d682bfae648ed25f11e2791/notebooks/data_exploration.ipynb
[prep]: https://github.com/HenriqueReduto/Data-Mining-Project/blob/5cfdd47612f8fbf51d682bfae648ed25f11e2791/notebooks/data_preprocessing.ipynb
[henrique]: https://github.com/HenriqueReduto/Data-Mining-Project/blob/5cfdd47612f8fbf51d682bfae648ed25f11e2791/notebooks/clustering/henrique_school_differences.ipynb
[alvaro]: https://github.com/HenriqueReduto/Data-Mining-Project/blob/5cfdd47612f8fbf51d682bfae648ed25f11e2791/notebooks/clustering/alvaro_habits_performance.ipynb
[inconsistencies]: https://github.com/HenriqueReduto/Data-Mining-Project/blob/5cfdd47612f8fbf51d682bfae648ed25f11e2791/notebooks/data_inconsistencies.ipynb
[checks]: https://github.com/HenriqueReduto/Data-Mining-Project/blob/5cfdd47612f8fbf51d682bfae648ed25f11e2791/notebooks/feature_checks.ipynb
[proposal]: https://github.com/HenriqueReduto/Data-Mining-Project/blob/5cfdd47612f8fbf51d682bfae648ed25f11e2791/docs/feature_roles_proposal.md
[oldprep]: https://github.com/HenriqueReduto/Data-Mining-Project/blob/5cfdd47612f8fbf51d682bfae648ed25f11e2791/notebooks/aitest/GroupXX_DMI_2627_Preprocessing.ipynb
[oldmodel]: https://github.com/HenriqueReduto/Data-Mining-Project/blob/5cfdd47612f8fbf51d682bfae648ed25f11e2791/notebooks/aitest/GroupXX_DMI_2627_Modelling.ipynb
[reference]: https://github.com/HenriqueReduto/Data-Mining-Project/blob/5cfdd47612f8fbf51d682bfae648ed25f11e2791/notebooks/reference/GroupXX_DMI_2627_EDA.ipynb
[readme]: https://github.com/HenriqueReduto/Data-Mining-Project/blob/5cfdd47612f8fbf51d682bfae648ed25f11e2791/README.md
