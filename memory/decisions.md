# Decisions

Entries are current unless marked otherwise. Setup entries are dated 2026-11-10; later decisions carry explicit dates. Evidence is the user's decisions and inspected source files where specified.

## School median for unknown parental education
- Date/status: 2026-12-15; explicitly requested by the user.
- Decision: students with both parents' education unknown get the median parent_edu of their own school (GP 3, MS 2), not the median of all students. Applied in notebooks/clustering/stan_family_context.ipynb (cells 28-29) and notebooks/clustering.ipynb (cell 6).
- Evidence: only 2 students are affected, both GP; overall median and GP median are both 3, so results are unchanged. Fresh-kernel copies (Python 3.14.10) reproduced every saved text output except the updated print line and float rounding in Stan's inertia lists.
- Also applied 2026-12-15 at the user's request: notebooks/final_clustering_stan.ipynb (cell 9) and notebooks/clustering/final_clustering_alvaro.ipynb (cell 3). Fresh-kernel copies reproduced all saved text outputs; only figure-size labels differed (display resolution).

## Simplified school-comparison notebook
- Date/status: 2026-12-14, revised 2026-12-15 at the user's request. Existing notebooks unchanged; replacement of the annex in final_clustering.ipynb not decided.
- File: notebooks/clustering/henrique_school_differences_Claude.ipynb (23 cells, 10 code). Shared model on all 649 students; school used only for comparison.
- User decisions (2026-12-15): 28 features = all except school, reason, G1, G2, Dalc and Walc, with total_alc = Dalc + Walc described as an alcohol-rating score (12 numerical z-scores + 16 categorical one-hot, 72 columns). Purity search and separate per-school clustering removed (user judged them not meaningful). User asked that the justification state that the 28-feature set itself brings low stability, and that the notebook not show any comparison with the earlier 7-feature set. Final choice (user, 2026-12-15): K-means k=4 (k=5 was applied briefly, then corrected by the user).
- Models compared at k=2-8: K-means, Ward/average/complete, K-Prototypes (Huang), MiniSom 11x12 + Ward, Spectral, GMM (diagonal), plus DBSCAN/HDBSCAN grids. FCM not applied (scikit-fuzzy not installed).
- Verified evidence: K-means bootstrap ARI with 28 features 0.801/0.669/0.458/0.413 (k=2-5) and 0.36-0.46 for k=4-8; same method on the 7 earlier features 0.64-0.74 for k=4-8 (internal evidence only; not shown in the notebook). K-means silhouette 0.106 at k=2, flat 0.049-0.053 for k=4-8; k=4 is the most stable of k=4-8 (0.458) and its smallest cluster has 76. k=4 is an interpretability choice, not a metric optimum.
- k=4 profiles: Typical, good grades 271; Quieter, less involved 157; Social life and alcohol 145; Low grades and failures 76. Prevalence GP vs MS: 49.4/27.4, 21.5/29.2, 21.5/23.9, 7.6/19.5. At k=5 a high-study group of 32 (5 MS) splits off, mostly from Typical. Lowest-grade cluster more common in MS for six models x k=2-8 (1.7-22.5 pp).

## School-pure cluster experiment rules
- Date/status: 2026-12-10; rules validated by the user before building two experimental notebooks in notebooks/aitest/.
- Target 100% one-school purity, fallback 90%; a cluster counts only if its specific school contributes at least 10% of that school's students (43 GP, 23 MS), justified conceptually (recognizable, plannable student type), not by chance probabilities. Purity reported with lift against school share (Practical 3 concept).
- Features: all except school and reason; G3 only (G1/G2 excluded as near-duplicates). Prepared data unchanged, including school-conditioned imputation. Numerical z-scores (scaler on all students) plus unscaled one-hot categories; K-Prototypes on z-scores plus raw categories.
- Models: K-means, hierarchical (Ward/average/complete), spectral (10/20 neighbours), SOM prototype clustering (K-means/Ward), K-Prototypes; k=2-15. Density and soft models excluded. Best = purity rule, purity, own-school size; then 80% subsampling stability (Jaccard). No permutation test (not in course materials) and no decision tree.
- Within-school variant: fit per school; other-school students placed in a cluster only within its 95th-percentile member distance to the centre.
- kmodes 0.12.2 installed with pip --user in Python 3.14.10 at the user's explicit approval; scikit-fuzzy deliberately not installed.
- Scope (user decision 2026-12-10): both notebooks stay as experiments in notebooks/aitest/ and are not part of the final notebook or report.

## Henrique notebook completion and recommended final model
- Date/status: 2026-12-10; user explicitly requested applying the completion list, then approved K-means k=5 as the final model the same day. Wider group agreement has not been recorded.
- Decision: K-means k=5 on the seven-feature/nine-column matrix (random_state 42, n_init 20), with K-means k=2 exported as the robust companion. Ward not retained.
- Evidence (fresh run, Python 3.14.10, sklearn 1.9.1): bootstrap mean ARI K-means 0.814/0.724/0.690/0.652 (k=2-5) vs Ward ~0.49-0.51; k=5 cluster Jaccard mainstream 0.807, failures 0.805, high study 0.642, long travel 0.639 (reappears in 65/100 resamples), absences/alcohol 0.602. K-means robust to 99th-percentile capping, activity exclusion/down-weighting and overall-median imputation (ARI >= 0.83); log1p durations removes the high-study and long-travel profiles (ARI 0.257 at k=5).
- Persistent school finding: previous-failures/lower-grades profile 14.6-16.0 pp more prevalent in MS across all scenarios (final 22.1% MS vs 7.1% GP). High study more common in GP but setting-dependent; absences/alcohol and long-travel differences small or setting-dependent.
- FCM moved unexecuted to notebooks/clustering/archive/henrique_fcm_unexecuted.ipynb (scikit-fuzzy absent; GMM covers soft clustering). SOM kept as a visual exploration only. Zero-fill of failures/absences kept as documented baseline: raw file has no recorded zeros for either (551/260 blanks).
- The five-feature baseline archive named in the entry below (notebooks/reference/henrique_school_differences_five_feature_baseline.ipynb) is absent from this checkout; the notebook no longer references it.

## Replace family size with combined alcohol rating in Henrique notebook
- Date/status: 2026-12-02; explicitly requested by the user, superseding famsize inclusion for this notebook.
- Decision: total_alc = Dalc + Walc replaces famsize among clustering features; activities remains included. Dalc and Walc remain unchanged and appear separately in original-unit profiles.
- Interpretation: Sum of two ordinal ratings with equal weighting, not a measured quantity or validated consumption scale. Distinct weekday/weekend patterns can share the same sum.
- Working notebook: notebooks/clustering/henrique_school_differences.ipynb. No changes to prepared CSV or other students' notebooks.

## Expanded features for Henrique's school comparison
- Date/status: 2026-12-02; user explicitly requested notebook revision to add activities and famsize.
- Features: G3, studytime, failures, absences, traveltime, famsize, activities. School remains a profiling/comparison label.
- Implementation: StandardScaler for the six numerical features; full unscaled one-hot activities indicators preserve yes/no/Unknown without ranking. This encoding and relative weighting are provisional implementation choices, not a user-selected final methodology. Different activity responses contribute squared distance 2; rare Unknown indicators are not individually standardized.
- Evidence: Current prepared CSV has 649 rows, activities no=320, yes=298, Unknown=31; famsize is complete with positive values 1?9. No new imputations or family-size corrections were applied. Existing prepared corrections are not thereby validated or finally approved.
- Preservation: Five-feature executed baseline archived at notebooks/reference/henrique_school_differences_five_feature_baseline.ipynb. Revised working notebook outputs cleared to prevent reuse of obsolete results.

## Refresh agent guidance from newly supplied course files
- Date/status: 2026-12-02; explicitly requested by the user.
- Scope: Preserve three ZIPs in labs/ and three PDFs under docs/references/private/course/; update AGENTS, baseline, task references and memory index using source inspection, not executing exercises.
- Evidence: All six source-copy SHA-256 checks passed; three ZIP CRC checks passed; nine notebook sources parsed; 225 PDF pages text-extracted with representative diagrams visually checked. Exact references and hashes are in course-reference/course-update-2026-12-02.md.
- Consequence: Practical 5 SOMPY and lecture-supported spectral clustering/z-scores/QE/TE replace the prior lack-of-source claims. Mandatory project algorithms and final SOM implementation are not established solely by coverage. No dependency installations or analysis notebook changes authorized by this source update.

## Use MiniSom for Henrique's SOM implementation
- Date/status: 2026-12-02; user explicitly approved adapting to MiniSom and installing its dependency after the missing-SOMPY diagnosis.
- Installed MiniSom 2.3.6 with --no-deps in C:/Users/alver/anaconda3/python.exe (Python 3.13.5). No NumPy downgrade or other package change was performed.
- Retain the same nine-column prepared matrix from seven conceptual features. Use provisional 10x12 rectangular PCA-initialized MiniSom, Gaussian neighborhood, Euclidean activation, seed 42, sigma 3, learning rate 0.3, explicit asymptotic schedules and 60,000 online random updates. This is an explained adaptation from Practical 5 SOMPY batch training, not a final validated parameter choice.
- Fresh Jupyter execution using that exact Anaconda interpreter passed all 22 notebook code cells, with outputs saved. Euclidean QE 1.1462; cardinal-neighbor TE 0.1032; MiniSom diagonal-allowed TE 0.0247; occupied units 114/120. The two adjacency conventions are explicitly distinguished. This was a separate fresh kernel, not control or restart of the user's open VS Code kernel.
- Next: U-matrix/component planes and school-normalized overlays, followed by justified prototype segmentation and sensitivity checks. No final SOM clusters selected.

## Soft clustering with numerical-only GMM
- Date/status: 2026-12-02; user explicitly requested soft clustering and selected "GMM on numerical features; profile activities" in the clarification.
- Features: G3, studytime, failures, absences, traveltime, total_alc, using existing numerical z-scores and all 649 rows. Activities and school are for profiling, not fitting.
- Added experiment: component counts 2-6, full/diagonal covariance, floors 0.001/0.01, five EM initializations and seed 42. BIC selects only a provisional review candidate among converged fits. Covariance-floor sensitivity, weighted original-unit profiles, activity proportions, school-average memberships and uncertainty are explicit.
- Compare partition summaries to a separate K-means fit on the identical numerical-only matrix; preserve earlier seven-feature models. Gaussian assumptions are approximate for counts, bounded grades, ordinal alcohol sum and imputed values. Posterior concentration does not prove calibration or true educational classes.
- No new dependencies required; scikit-learn is already present in the confirmed Anaconda environment. Fresh Anaconda Jupyter validation subsequently passed all 31 code cells with saved outputs. Lowest BIC was at six components, the search boundary; final component count and model acceptance remain unresolved.

## Incorporate the last density/soft-clustering class into agent guidance
- Date/status: 2026-12-02; user explicitly identified the supplied PDF as the last class and requested applying it to agent files.
- Source: docs/references/private/course/DMI_Density_and_Soft_Clustering_2627.pdf, 112 physical pages, SHA-256 0ba5d01795737b4235e903490005ffda2eaa1f874adc9ee11eee73a3814fd506. Copy matches Downloads original; text extracted and relevant passages reviewed; pages 35/50/86 visually checked.
- Consequence: DBSCAN/HDBSCAN, FCM, GMM/EM/BIC and method-dependent validation (including silhouette caveats, CH/DB/DBCV, ARI and bootstrap stability) now have direct lecture evidence. See course-reference/density-soft-final-class.md for precise page references and adaptations.
- Boundary: Does not require every taught model, expand experiments, alter feature decisions, install packages or validate existing results. The user's numerical-only GMM choice remains current; density/soft category requirements already have DBSCAN/GMM experiments.

## Add HDBSCAN after DBSCAN in Henrique notebook
- Date/status: 2026-12-02; user explicitly requested applying HDBSCAN, placing it after DBSCAN and analyzing results.
- Implementation: sklearn.cluster.HDBSCAN already available in the approved Anaconda environment; no installation required. Main experiment uses unchanged seven conceptual features/nine-column prepared matrix. Explore min_cluster_size 10/20/30/50 and min_samples 5/10/20 with Euclidean distance and eom extraction.
- Review candidate 20/10 is illustrative, not automatically selected by silhouette. Keep all noise students in school denominators and distinguish assigned membership strength from GMM responsibilities.
- Diagnostic: separate six-numerical-feature fit at 20/10 checks whether activities indicators drive the assigned groups. This does not replace the primary feature selection. DBCV and bootstrap validation are not computed by this addition.

## Add Fuzzy C-means as an additional soft-clustering experiment
- Date/status: 2026-12-02; user explicitly requested applying FCM in the soft-clustering work.
- Implementation added to Henrique notebook using the same six numerical inputs as GMM, activities reserved for profiling. Course source: final density/soft lecture pages 34-44. scikit-fuzzy cmeans uses features-by-students input and clusters-by-students memberships; reconstruct student-indexed outputs by transposing.
- Compare c=2-6 at m=2 across seeds 42/7/21; provisional c=5 for detailed review, not final selection. Inspect fuzzifier sensitivity. Objective comparisons are within fixed c/m; FPC and maximum membership are not model correctness. FCM profile-center weights are u**m, school-average memberships use u, and degrees are not Gaussian posterior probabilities.
- Dependency status: scikit-fuzzy absent in confirmed Anaconda kernel. Requested approval to install with --no-deps; pending. No new package installed and no FCM runs performed at this entry.

## Explain code blocks with concise stage comments
- Date/status: 2026-11-24; confirmed user preference.
- Evidence: The user requested direct comments explaining code blocks in a few words, clarified that larger blocks should explain more, then explicitly requested applying this preference to AGENTS.md and memory for future coding.
- Decision: Begin each logical Python block with a brief English purpose comment. For longer blocks, add concise comments before meaningful internal stages, explaining non-obvious selections, calculations, loops, transformations, plots and checks.
- Scope: Future proposed or directly edited project Python code, including notebook cells and `.py` files. Short blocks need only a short comment; avoid line-by-line narration. Preserve short Markdown introductions above notebook steps.
- Boundary: This style preference does not authorize unrelated code edits or methodological changes. Comments must accurately describe the code and preserve the distinction between assumptions, checks and verified findings.
- Guide: See the comment-style section in `course-baseline.md`.

## Retain family size in separate correction-scenario notebooks
- Date/status: 2026-11-17; retention direction confirmed, numerical correction method provisional.
- Evidence: The user reports that the professor considered dropping `famsize` excessive, clarifies that the student is excluded from its count, and explicitly requests new exploration and preprocessing notebooks around retaining/correcting it.
- Scope: `notebooks/aitest/data_exploration_famsize.ipynb` and `notebooks/aitest/data_preprocessing_famsize.ipynb`; existing notebooks remain preserved for comparison. The earlier exclusion decision below describes the historical pipeline, not the new variant.
- Preserve recorded positive counts, including 1. Neither parental education nor guardianship establishes household membership. `guardian = other` follows the same residence caveat as mother/father. Do not force size-1 / Pstatus-T observations to 2.
- Candidate scenario: zero/missing sizes are estimated from positive recorded sizes by recorded Pstatus + guardian median, falling back to Pstatus then overall median; round half upward. Raw grouping keys prevent imputed guardians from becoming evidence. These are modelling assumptions requiring review, not recovered household counts or professor-prescribed rules.
- Raw CSV checks in this session: 649 students; famsize 0: 57, 1: 48, missing: 3. For zero counts, guardians mother/father/other/missing: 40/13/2/2. Education `None` remains a recorded category, not an absent parent.
- Outputs are isolated under `outputs/famsize_scenario/`, including a per-row correction audit. Final adoption and clustering sensitivity remain pending.

## Missing failures and absences become zero
- Date/status: 2026-11-12; current, explicitly reconfirmed by the user.
- Decision: Replace missing `failures` and `absences` with 0 in the working dataset used for analysis and clustering.
- Reason: The user selected the interpretation that blank entries represent no previous failures or absences.
- Scope: These two columns in the working dataset. Apply the rule consistently in subsequent preprocessing and interpretations.
- Evidence: User stated, "We will keep the missing failures and absences as 0", after reviewing background experiments that used a different treatment, then requested inclusion in agent files.
- Qualification: This is an adopted methodological assumption. Confirmation of the source/export meaning of blanks remains pending. The attached experiments' unresolved-count treatment is superseded for the current working approach.

## Missing Yes/No responses become "Unknown"
- Date/status: 2026-11-15; current, explicitly decided by the user.
- Decision: Fill missing values in the eight Yes/No features (schoolsup, famsup, paid, activities, nursery, higher, internet, romantic) with the category "Unknown" in `student_data_clean`.
- Reason: Avoid guessing an answer. Justified with the exploration finding that Yes/No missingness rarely overlaps (140 students with at least one missing response, 135 with exactly one, largest pairwise overlap 2).
- Consequence: Each Yes/No feature has a third level, which the later encoding step must handle.
- Related user choices the same day: `data_exploration.ipynb` stays the group's exploration notebook; preprocessing extends the existing `data_preprocessing.ipynb`; remaining missing values are treated in descending order of missing count; notebook edits must match the existing notebook's formatting and structure.

## Grouped medians for study and travel time
- Date/status: 2026-11-15; current, explicitly decided by the user ("same method as GroupXX_DMI_2627_EDA").
- Decision: Missing `studytime` → median of the student's school (GP 203.5, MS 156). Missing `traveltime` → median of the student's school + address group (GP-R 19, GP-U 9, MS-R 25, MS-U 17). Medians come from recorded values, computed before school/address are themselves filled.
- Evidence: all 14 study-time and 11 travel-time gaps have recorded school and address, so no fallback was needed; both checks assert recorded values unchanged.

## Ratings, categorical unknowns, and school
- Date/status: 2026-11-15; current, explicitly decided by the user.
- Ratings (famrel, freetime, goout, Dalc, Walc, health): missing → column median (4, 3, 3, 1, 2, 4).
- `Pstatus`: missing → "U" (user's choice). Medu, Fedu, Mjob, Fjob, reason, address: missing → "Unknown" (user asked for "same logic"; the agent used the full word because "U" already means Urban in `address`). Education "Unknown" stays distinct from literal "None"; it has no rank, which encoding must handle.
- `school`: missing (1) → mode (GP).
- `sex`: missing (10) → new category "U" (user chose a new value over the mode; "U" follows the single-letter F/M coding, as for Pstatus).
- `guardian`: missing (8) → mode (mother).
- `famsize`: excluded from the working dataset (user decision). Evidence: 57 zeros + 31 size-1 with Pstatus T = 88 inconsistent records (13.56%), plus 3 missing = 91 (14.02%); values cannot be derived from other features; correlation with G3 −0.06; family context kept through Pstatus, guardian, famrel, famsup. Its 3 missing values therefore need no treatment.
- Result: `student_data_clean` has no missing values (649 × 32), asserted in the notebook.

## Separate exploration and preprocessing notebooks
- Date/status: 2026-11-12; current, explicitly requested by the user.
- Decision: Use `notebooks/data_exploration.ipynb` for analysis and `notebooks/data_preprocessing.ipynb` for filling missing values and evaluating duplicate records.
- Scope: Both load `../data/raw/student_data.csv` independently from `notebooks/`. Exploration uses recorded values, including original missing counts. Preprocessing applies the zero-fill decision to failures and absences.
- Evidence: User requested dividing the combined working notebook into these two named files with those responsibilities.
- Preservation: The combined notebook remains a reference snapshot. Original source cells were accounted for in the split; a malformed zero-family filter was corrected in exploration.

## Expanded class baseline for code agents
- Date/status: 2026-11-12; current, confirmed after the grilling interview.
- Decision: Keep core rules and an exact lab-source index in `course-baseline.md`, with separate exploration, preprocessing, visualization, and modelling references under `course-reference/`.
- Reason: Give code agents task-specific patterns, concise syntax explanations, expected outputs, validation checks, and exact zero-based source-cell citations.
- Scope: Prefer short student-data adaptations. Retain lab examples where student adaptation would require an unapproved methodological choice. Explain corrections and newer syntax, and distinguish source patterns, project adaptations, and extensions.
- Evidence: User answered yes to all four interview choices and confirmed the final five-file structure before implementation.

## Guided learning is a project objective
- Decision: Teach Python coding through small explanations, user attempts, and review. Provide full solutions on request or when the user is stuck.
- Reason: The user has model experience and specifically wants to understand the code and programming basics.
- Scope: Analysis, notebook work, and later dashboard development. Explain relevant syntax and outputs rather than assuming programming fluency.
- Evidence: User stated the learning objective, accepted the teaching recommendation, and confirmed the project brief.

## User writes notebook code by default
- Decision: The agent may inspect material and maintain project documentation directly. It proposes notebook changes for user implementation; direct notebook code edits require an explicit request. Consequential methodology choices go to the user.
- Reason: Preserve user participation and understanding.
- Scope: Ongoing project work. Approval of setup documentation is not permission to implement the project.
- Evidence: User agreed to the proposed agent boundaries and confirmed the brief.

## Environment and class baseline
- Decision: Use Jupyter notebooks in VS Code and follow the supplied lab notebooks' explicit, sequential coding and teaching patterns. Adapt Colab setup to VS Code and explain necessary departures.
- Reason: Notebooks are the assignment's required code deliverable; the user selected VS Code and asked to match class style.
- Scope: Notebook structure, code examples, and review. Lab algorithms and parameters are not automatically approved analysis choices.
- Evidence: User supplied `labs/`, requested its use as baseline, and confirmed the resulting rule. Notebook submission requirements: assignment PDF page 7. Source index: `course-baseline.md`.

## Start with data understanding and preprocessing
- Decision: Make auditing/completing exploration and preprocessing the first objective while retaining the whole assignment in the brief.
- Reason: Existing work contains unverified cleaning assumptions and incomplete exploration.
- Scope: First active plan in `../PLAN.md`.
- Evidence: User accepted the proposed first milestone; `data-audit.md` records the supporting findings.

## Dashboard as Knowledge in Action
- Decision: Deliver a dashboard. Defer exact features, technology, packaging, and hosting decisions to after initial exploration, before finalizing clustering, with the user owning approval.
- Reason: The user explicitly selected a dashboard; the assignment allows it as one practical outcome.
- Scope: Full project; no dashboard implementation or publishing is part of setup.
- Evidence: User said "Then lets do a dashboard" and confirmed the brief. Assignment PDF page 4 permits the approach.

## Preserve supplied material
- Decision: Preserve all supplied source files, original notebooks, and labs; exclude `Loop paragraph.loop` as a source. Use `notebooks/` as the notebook directory.
- Reason: Retain existing group work and class references while validating assumptions.
- Scope: Inputs and reference work. Choose the working notebook before new code; keep both original copies available.
- Evidence: User agreed to preservation, excluded the Loop file, and confirmed they had renamed the notebook folder.

## Deferred project details
- Decision: Resolve kernel and working-notebook choice before first project execution/editing; methodological decisions at their evidence-based analysis steps; dashboard scope at the trigger above; group identity and defense scheduling before submission preparation.
- Reason: These do not block documentation setup, but affect later implementation and delivery.
- Scope/owner: See the full decision/impact/owner/trigger table in `../docs/project-brief.md`.
- Evidence: Confirmed brief. No unprovided group number, student identities, kernel, or defense date has been assumed.

## Workspace organization amendment
- Date/status: 2026-11-10; current.
- Decision: Adopt the user-supplied workspace structure and minimum .gitignore; add README and command evidence; separate raw/private data, reference documents, reusable source, tests, maintenance scripts, skills, and generated outputs. Preserve original file contents while relocating them into these areas.
- Reason: Make ownership, navigation, private inputs, outputs, and commands explicit for humans and agents.
- Scope: Project workspace and shared red-project-setup skill/templates. Supersedes the original setup restriction on reorganization only for these requested content-preserving relocations. Existing teaching and direct-notebook-edit boundaries remain current.
- Evidence: User explicitly requested updates to both the project and skill and supplied section 10 Workspace setup, its directory tree, and minimum ignore entries. New paths are documented in ../README.md.
- Validation: source hashes preserved; workspace helper and documentation links checked; skill validator passed.

## Simplify clustering code for the project defence
- Date/status: 2026-12-15; user explicitly requested simplification of notebooks/clustering.ipynb and notebooks/clustering/henrique_school_differences.ipynb.
- Decision: use explicit feature roles, named intermediate calculations, ordinary loops, short purpose-led cells and visible per-model fitting. Keep coding-source references outside the notebooks in memory/clustering-code-simplification.md.
- Preserved: data, imputation, scaling, transformations, selected models/k, grids, seeds, starts, stability procedures, school denominators and substantive conclusions. The family label-matching count was replaced by the membership cross-tab and ARI; assignments are unchanged.
- Evidence: fresh-kernel simplified runs passed 38 and 21 code cells. All 41 captured before/after result objects match within 1e-10; all seven chart PNG hashes are identical. Data and unrelated notebook hashes were preserved. Current cell map and exact source references are in the linked note. Native VS Code rendering and formal nbformat-schema validation were not performed.
