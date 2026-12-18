# Decisions

**16 December 2026 — Perspective comparisons.** Use the current `notebooks/final_clustering.ipynb` for the six Background, seven Support and six Habits inputs. The three dedicated notebooks compare 3–5 groups without changing the combined model. For density methods, record which counts occur in the grid, coverage and noise. Compare against K-Means on the same assigned rows. Keep GMM numerical only. Grades and school composition enter the interpretation after fitting, with school also used to fill missing answers.

**16 December 2026 — Four Habits groups.** Section 3 of `background_support_habits.ipynb` uses four clusters for K-Means and Spectral. They agree on 604 of 649 assignments after label matching (ARI 0.820). K-Means profile sizes are 201, 106, 179 and 163. Section 3.5 compares H4 with the other three profiles combined. All 16 Support × Habits pairs occur, ranging from 14 to 78 students.

**16 December 2026 — Selected Background grouping.** Use three Background clusters in `background_support_habits.ipynb`. B1 — Higher Educational Background (328), B2 — Lower Educational Background (246) and B3 — Academic Vulnerability (75). Section 1.4 reports mean resampling ARI 0.991. Adding occupations leaves all assignments unchanged. Section 1.8 reports 37 low final grades among 75 early flags and 90 among 168 students on the G2 list. Support and Habits keep four and five clusters respectively.

**16 December 2026 — Four Support groups.** In `background_support_habits.ipynb` use four groups for Support K-Means and Ward. Section 2 reports 231 smaller households, 202 larger households, 99 students with lower relationship ratings and 117 with longer journeys. K-Means mean resampling ARI is 0.959, Ward 0.354 and agreement 0.374. Section 4 covers 20 pairs of 12 to 65 students.

**16 December 2026 — Age in Background.** In `background_support_habits.ipynb` standardise age alongside failures and parent_edu. Keep nursery, address and Pstatus. Section 1.4 reports mean resampling ARI 0.908, rising to 0.960 with occupations, which change three flags. Section 1.8 shows 36 low final grades among 73 B4 students. The exploratory rule of at least two prior failures or one at age 17 or above identifies 41 among 82. The B4-based G2 list includes 90 low final grades among 167.

**16 December 2026 — Selected Background inputs.** Include Pstatus alongside failures, nursery, address and parent_edu. Replace U in Pstatus with each school's mode and encode T as 1 and A as 0. In Section 1.4 of `background_support_habits.ipynb`, adding Mjob and Fjob leaves assignments unchanged and reduces mean resampling ARI from 0.981 to 0.864. Keep both occupations outside the selected fit.

**16 December 2026 — Background sensitivity.** Section 1.4 of `background_support_habits.ipynb` retains four inputs. Adding Mjob, Fjob and Pstatus increased encoded columns from 5 to 16. All assignments matched (ARI 1), including 29 B4 students. Mean resampling ARI fell from 0.964 to 0.864 using prepare_matrix (0.835 with Pstatus placed after the address indicators).

**16 December 2026 — Paid lessons in Support.** In `background_support_habits.ipynb` use 4 Background, 7 Support and 6 Habits inputs. Paid lessons describe extra academic help. Lack of paid lessons alone cannot establish a financial barrier. Section 4.7 shows that Support captures 0.5% of variation in paid lessons, 0.2% in school support and 0.7% in family study support. All 25 combinations occur with 9 to 50 students per pair.

**16 December 2026 — Background, Support and Habits variant.** In `notebooks/background_support_habits.ipynb`, exclude age. Background uses failures, nursery, address and highest parental education. Support uses internet, capped travel time, famrel, famsup, famsize and schoolsup. Habits uses seven inputs without schoolsup. Section 1.4 reports higher education plans among 285/294 known B1 responses and 277/334 elsewhere. B4 matches the 29 students with two or more prior failures exactly. Section 1.8 shows 152 students on the G2 list including 90 of 100 below 10 in G3. Support captures only 0.1% of variation in schoolsup and 0.9% in famsup, so check individual responses.

**16 December 2026 — Two stages of follow-up.** In `three_perspectives.ipynb` sections 1.6–1.8, B4 identifies 72 potential early check-ins if inputs are available before G1. G2 below 10 takes priority for 49 of these students and 96 others. The remaining 23 stay on the check-in list. Monitor declines during regular contact. Adding every decline would increase workload from 168 to 283 with the same 90 of 100 low G3 results reached in this cohort. Section 4.4 maps both stages using the same denominators.

**16 December 2026 — School choice.** Exclude `reason` from Student Background. Address and travel time describe current travel constraints more directly. Section 1 of `three_perspectives.ipynb` reports a silhouette of 0.253 and mean resampling ARI of 0.931. B4 includes 72 students.

**16 December 2026 — Three perspectives.** Exclude health and romantic status from clustering because neither gives a specific measure of study or social routines. In section 3.5 of `three_perspectives.ipynb`, 17/108 in H4 and 40/134 in H5 rated health 1 or 2. In section 3.6, count a teacher in either recorded parental occupation as yes. Require two known non-teaching occupations for no. Exclude unknowns from percentages (3 in H2 and 18 elsewhere). Teacher shares were 18/97 in H2 and 73/531 elsewhere. These comparisons describe the fitted profiles and cannot establish causes.

2026-12-16 — Adopted four Family inputs in three_perspectives.ipynb. Student Background keeps its name and eight inputs. G2 below 10 prompts review, B4 or negative progression otherwise suggests an optional check-in. Section 1.6 finds 89/100 low final grades reached by G2 alone and 90/100 by any signal. Section 4 compares the two labels with 14 inputs. No prospective validation.

2026-12-16 — In three_perspectives.ipynb, section 2.5 tests four Family inputs separately (645/649 matched). Section 4.3 gives 90.5% mean retention for both labels over 20 subsamples with fixed preparation. Section 4.4 finds G3 MAE 2.266 for the labels, 2.177 for 17 inputs and 2.409 for the mean in five held-out folds. Neither representation beats the mean on progression. These comparisons start from the prepared CSV.

2026-12-16 — Student Background stays fixed and serves as context for review. Only Family Context and Habits & Activities define combinations in section 4 of three_perspectives.ipynb. B4 flags 68 students and misses 65 of the 100 final grades below 10. All 25 pairs occur, ranging from 9 to 39 students.

2026-12-16 — The separate three-perspective design uses 8 Student Background, 7 Family Context and 10 Habits & Activities inputs. In `notebooks/three_perspectives.ipynb` section 4, 98 of 100 combinations occur and 38 contain 1–4 students. G2 minus G1, G3 and school are outcomes. School also defines imputation groups. The original final clustering notebook is preserved.

2026-12-16 — School Comparison excludes health and romantic from fitting and keeps both in the profile table. Sections 1 and 3 share caps of 547 study minutes and 53.5 travel minutes. Section 4 shows that More prior failures includes 31 of 100 students below 10.

2026-12-16 — The user set School Comparison to four groups only. Family Background and Habits & Access retain five each. In final_clustering.ipynb sections 1 and 4, the four school groups contain 69, 192, 131 and 257 students. More prior failures appears in 23 of 25 combinations. The separate working copy is outside the final analysis.

2026-12-15 — The user restored five school clusters. Section 1 of final_clustering.ipynb uses the 27 inputs and names from clustering.ipynb. This supersedes the three-group decision. Section 4.4 focuses on More prior failures (61 students, 20 combinations, 31 below 10). All grades remain outside the fit.

2026-12-15 — Exploratory only. In `notebooks/aitest/school_grade_comparison.ipynb` the three-grade fit grouped 73/100 students below 10 in the lowest cluster (baseline 38). G3 plus progression had the highest mean bootstrap ARI (0.712 across 30 draws). No model change adopted.

## School profile alignment adopted on 2026-12-15

The user adopted the three-cluster school comparison. Section 4.4 of final_clustering.ipynb shows 24, 20 and 24 combinations for Underperforming, Average and Overperforming respectively. Cramér’s V for the 25 × 3 counts is 0.533. Underperforming contains 38 of 100 students below 10 and 38 others. Shared inputs limit independent validation.

## School Comparison first test with three clusters, 2026-12-15

The user requested Underperforming, Average and Overperforming. Section 1 of final_clustering.ipynb retains the 27 inputs and uses pooled G3 means after fitting to order these names. Groups contain 76, 199 and 374 students. Mean bootstrap ARI is 0.620 and silhouette is 0.068. The school-specific grade order holds but individual grades overlap. The original five-group benchmark remains in clustering.ipynb.

## Five Family clusters selected, 2026-12-15

The user selected five Family clusters in final_clustering.ipynb. This supersedes the earlier four-group choice. Section 2.5 reports 160 and 142 students in smaller families with higher and lower parental education, 144 and 119 in larger families respectively, and 84 with lower relationship ratings. Mean subsample ARI is 0.956, silhouette 0.240 and Ward agreement 0.651. Section 4 covers all 25 combinations and Cramér’s V is 0.115.

## Standardised two-profile comparison, 2026-12-15

The user requested StandardScaler and retained time caps. In final_clustering.ipynb, standardise the three Family and six Habits & Access numerical or ordinal measures and keep binary answers at 0/1. Study time is capped at 547 minutes and travel time at 53.5 before scaling. Keep four and five groups for comparison. Mean K-means subsample ARI is 0.814 and 0.706 respectively. Five Family groups are more stable (0.956). Section 3.5 shows the former binary answer patterns alone now match at most 230 and 210 assignments respectively. Section 4 shows all 20 combinations and V = 0.103.

## Earlier two-profile comparison with MinMax scaling, superseded 2026-12-15

The user selected K-means, checked against Ward for Family and spectral clustering for Habits & Access, prioritising four or five groups. The notebook uses four Family groups (Ward ARI 1.000) and five Habits & Access groups (spectral ARI 0.971 at 30 neighbours). Four Habits & Access groups have greater stability. Five distinguish the 44-person guidance profile. These are working selections based on inputs and stability. Grades were kept outside selection.

Sections 2.5 and 3.5 show that filled famsup and nursery reproduce Family, while activities, internet and higher reproduce Habits & Access. Section 4 shows all 20 combinations, Cramér’s V 0.085, and 22 of 66 students without higher education plans outside the guidance profile. Recorded answers remain necessary for outreach.

## School modes for categorical responses in the two focused models, 2026-12-15

The user corrected the earlier median instruction. For final_clustering.ipynb, fill unknown categorical responses with the within-school mode of recorded answers before encoding. GP and MS modes are yes for famsup, nursery, higher and internet and no for schoolsup and paid. Activities has mode yes in GP (207 yes, 197 no) and no in MS (91 yes, 123 no). The derived ordinal parental education score retains the school median for two missing scores. The broad comparison retains the original one-hot treatment.

In the earlier MinMax run, the four-group Family partition matched famsup and nursery patterns exactly (ARI 1).

## Access and support in the combined analysis, 2026-12-15

The user extended Yassir's five-feature model to cluster_combinations.ipynb. Sections 4–8 retain the existing Family and Habits K-means assignments. The ordered access assignments match Yassir's annex and clustering.ipynb. Of 80 combinations, 77 occur and 13 are singletons. Cramér's V rounds to 0.138 for both Access pairs and 0.059 for Family × Habits. All three fits exclude G3. Earlier combined counts refer to superseded models.

## Access and support proposal implemented in two notebooks on 2026-12-15

The user requested the five-input proposal for Yassir's annex and section 4 of clustering.ipynb. Keep traveltime_clip, schoolsup, paid, higher and internet. Habits retains studytime, absences, freetime and activities. G3 is reserved for reporting. In both notebooks five K-means groups cover 649 students with silhouette 0.663 and identical named assignments. Section 4 checks recorded answers separately because the profiles miss 43 of 149 students without internet in the named group. The proposal has no recorded group approval for the other notebooks.

## Family inputs revised on 2026-12-15

The user approved parent_edu, famrel, famsize excluding the student and binary famsup. Remove home_support and internet from Family. Preserve prepared sizes and fill seven unknown famsup answers with the recorded mode (yes). School remains an indirect input through two parental education imputations. Grades are held out of Family.

The Family annex, both final notebooks and cluster_combinations produced identical named K-means assignments across 649 IDs with four groups (250, 133, 156, 110). Two groups recover the support answer (silhouette 0.494 versus 0.359 for four). The Family annex reports mean ARI 0.724 for 20 subsample fits predicting the full cohort. clustering.ipynb retains its separate Ward fit (ARI 0.658 against K-means). Sections 5–8 of cluster_combinations now show 60 observed combinations, Family × Plans V 0.128 and Family × Habits V 0.059. Earlier combination results are historical.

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
2026-12-15 — The user reserved Schools for comparing school profiles. Combine Family, Habits and Plans and support only. Keep GP/MS as reporting groups. In notebooks/cluster_combinations.ipynb sections 5–8, 649 students occupy 53 of 80 combinations and 34 of 100 grades below 10 occur in groups smaller than ten. G3 remains an input to Plans and support.

