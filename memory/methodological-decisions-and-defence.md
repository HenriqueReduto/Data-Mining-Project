# Project decisions and their defence

Reviewed: 15 December 2026. This is a defence guide to the current student-clustering workflow: what we chose, why the choice is reasonable, what it assumes, and what evidence would strengthen it.

**Code update, 15 December 2026:** the two clustering notebooks were simplified without changing their fitted results. Numerical cell positions below refer to the earlier hashed snapshot; use the headings or the [current cell map and validation note](clustering-code-simplification.md) for the revised code. The same models, feature treatments and methodological limitations remain.

## How to use this document

This document covers the major data, feature, modelling, evaluation, interpretation and delivery choices visible in the current notebooks and recorded project decisions. It consolidates their rationale; it does not approve new methodology or establish that every historical experiment remains part of the final solution.

- **Implemented:** present in the inspected notebook code. Implementation is not proof that the assumption is correct or that the current notebook has passed a fresh run.
- **Agreed:** explicitly chosen by the user in the project history.
- **Recommendation:** proposed for review; not a new approved treatment or an executed sensitivity result.
- **Unverified:** source meaning, approval, validation or delivery evidence is still missing.

The inspected local HEAD is `d70caa8207f6000a43113514d46a3e9c34928de8`. The working tree includes the local renames to `exploration.ipynb` and `preprocessing.ipynb`; this review includes those current files. This is not a new remote-main audit. Full file hashes appear at the end so this guide can be matched to the inspected snapshot.

Cell references below are **zero-based positions in the notebook JSON**, not Jupyter execution numbers. Notebook edits can change positions; the accompanying heading or variable name provides another way to locate the decision.

Current analytical sources:

- [Exploration](../notebooks/exploration.ipynb): recorded distributions, missingness, duplicate checks and relationships.
- [Preprocessing](../notebooks/preprocessing.ipynb): shared data treatments and CSV export.
- [Integrated clustering](../notebooks/clustering.ipynb): the four perspectives, fitted live from the prepared CSV.
- Exploratory references: [school profiles](../notebooks/clustering/henrique_school_differences.ipynb), [family context](../notebooks/clustering/stan_family_context.ipynb), [habits](../notebooks/clustering/alvaro_habits_performance.ipynb), and [school-support opportunities](../notebooks/clustering/yassir_school_impact.ipynb).

[decisions.md](decisions.md) preserves the historical approval record. Some entries describe superseded filenames, feature sets and models. For implementation, use the current code described here; where approval or validation is unclear, keep that distinction explicit. The [project brief summary](../docs/project-brief.md) records the assignment context; it is not evidence that a deliverable has been submitted.

## 1. Research question, population and workflow

| Decision and status | Defence | Limitation and verification |
|---|---|---|
| **Describe shared student profiles and compare their prevalence in GP and MS.** Agreed; implemented in clustering introduction and section 1. | A pooled model gives both schools a common reference. It separates the question of what profiles exist from how frequent they are in each school. | A pooled model creates shared categories by design. Their presence in both schools is not an independent test of population equivalence. Inspect within-profile school summaries and secondary separate-school fits. |
| **Use four perspectives within one connected story.** Agreed; implemented. | Broad school profiles establish the comparison; family adds context; habits and support features suggest practical follow-up. Different feature sets answer different questions. | These are overlapping descriptions of the same students, not four independent replications. Explain shared inputs when connecting their groups. |
| **Retain all 649 rows in the shared prepared dataset.** Implemented. | Dropping every student with any missing answer would discard substantial information and could alter the represented population. Feature-specific treatment retains the sample. | Retention replaces deletion with imputation assumptions; it does not eliminate bias. Report the affected rows and fields. Prepared school totals are GP 423 and MS 226, including one imputed school. |
| **Separate exploration, shared preprocessing and model preparation.** Agreed; implemented. | Exploration shows the recorded evidence; preprocessing supplies a consistent shared dataset; modelling copies hold question-specific transformations. This makes changes traceable. | Findings calculated before and after imputation can differ because their populations and values differ. Identify which table each statement describes. |
| **Keep raw data and use working copies.** Agreed; implemented through `student_data_clean` and model-specific tables. | Recorded observations remain available to audit every replacement and transformation. | Check observed-value preservation, row identity and input hashes. A complete output table alone does not establish correct cleaning. |
| **Keep exploratory author notebooks as references, not runtime inputs to the integrated notebook.** Agreed; implemented in clustering. | Each selected estimator is fitted live; the delivery does not depend on executing four exploratory notebooks or loading their saved labels. | The integrated notebook still requires the prepared CSV. Self-containment means independence from exploratory notebooks, not independence from shared data preparation. |

## 2. Loading, identifiers and data quality

| Decision and status | Defence | Limitation and verification |
|---|---|---|
| **Preserve literal education `None`; treat empty CSV fields as missing.** Agreed; preprocessing cell 4 and clustering cell 4. | `None` represents no formal education. Converting it to missing would erase a real category. | Raw checks find 6 `Medu` and 7 `Fedu` literal `None` entries, distinct from 27 and 19 blanks. Retain `keep_default_na=False, na_values=['']` on both raw and processed loading. |
| **Remove `Unnamed: 0` from analytical features.** Implemented; preprocessing cell 6. | An exported row index describes file structure, not student characteristics. Including it would create artificial distance. | Confirm it is excluded before duplicate checks and model fitting. Preserve row mapping separately. |
| **Export the source row index as `student_row_id`.** Agreed; preprocessing cell 77. | Stable IDs align transformations, labels and cross-perspective intersections for the same records. | This is an identifier for the supplied row, not a verified institutional student identifier. Preserve order and test uniqueness; it may change if a future raw file is reordered. |
| **Check duplicates on student attributes, excluding the exported index.** Implemented; exploration cell 9. | Unique row numbers can hide otherwise identical records. Checking attributes addresses repeated records. | Read-only recomputation finds zero exact duplicate attribute rows. Keep all rows; matching attributes would still not prove the same person was duplicated. |
| **Retain recorded grades, including zero.** Implemented; raw/processed grade equality checked. | A low or unusual recorded grade is not automatically a data-entry error. The student with G1=0, G2=11 and G3=11 shows that a zero need not imply continued zero grades. | Every recorded G2=0 is followed by G3=0 in this file, but that pattern does not establish the reason for the zeros. Avoid inventing withdrawal or absence explanations. |
| **Investigate apparent family inconsistencies rather than infer household membership from jobs, education or guardian.** Agreed principle; see exploration and historical decisions. | Guardian, parental status and parental education record different concepts. A surprising combination does not uniquely identify which field is wrong. | The current zero-family-size correction goes beyond this conservative principle; its specific assumption is documented below. |

## 3. Shared missing-value and correction decisions

All treatments in this section are implemented in [preprocessing](../notebooks/preprocessing.ipynb). The processed file has 649 rows, 33 analytical columns, a separate `student_row_id` column on disk, and no actual missing cells. Explicit unknown labels remain missing information despite passing `isna()` checks.

### 3.1 Missing absences and prior failures become zero

**Status:** agreed and implemented, cells 10–14. Missing `absences` (260) and `failures` (551) become zero in the working copy.

**Defence:** the project deliberately adopts the interpretation that blanks in these count variables represent no recorded event. This preserves the variables and all students rather than deleting the columns or assigning a typical positive event count.

**Qualification:** the dataset/export documentation has not confirmed that blanks mean zero. The raw file has no recorded zeros for these columns. In particular, replacing 551 failure blanks affects 84.9% of students and materially shapes any prior-failure profile. Approval makes this the current baseline, not a verified fact about the source system.

**How to verify or strengthen it:** obtain source clarification; retain the raw missingness masks; compare conclusions under plausible alternatives if clarification remains unavailable. Before/after counts and preserved observed values verify the code, not the meaning of a blank. Do not silently change this agreed baseline.

**Defence wording:** “We interpret missing count entries as zero as an explicit project assumption. We retain the original data and acknowledge that the segmentation depends on that interpretation.”

### 3.2 Keep missing Yes/No answers as `Unknown` in shared preprocessing

**Status:** agreed and implemented, cells 18–20. Applies to `schoolsup`, `famsup`, `paid`, `activities`, `nursery`, `higher`, `internet` and `romantic`.

**Defence:** an unanswered question is different from a recorded `yes` or `no`. Keeping a separate label preserves that distinction in the shared file and lets each modelling perspective evaluate its own representation.

Read-only checks confirm that **140/649 students (21.6%)** have at least one missing Yes/No response; 135 have exactly one. A feature with around 5% missing values does not imply that only 5% of rows are affected across all eight fields.

**Qualification:** `Unknown` can form clusters around response patterns when one-hot encoded. Low overlap between missing answers describes their distribution; it does not prove that the values are missing at random or that independent mode filling is unbiased. Avoid encoding a binary missing answer as 0.5 by default: that would assign it an intermediate numerical meaning.

**Verification:** compare recorded yes/no counts before and after shared preparation. For model-specific imputation, keep the original mask and compare resulting memberships, sizes and substantive findings with an alternative treatment.

### 3.3 Numeric and remaining categorical treatments

| Treatment and source | Defence | Assumption, limitation and verification |
|---|---|---|
| **`studytime`: each school's recorded median.** 14 gaps; cells 22–26. GP 203.5, MS 156 minutes. | The median is less affected by the long right tail than the mean. Conditioning on school preserves an observed contextual difference in study time. | Assumes missing students resemble the typical observed student in their school. School influences model inputs indirectly. Compare pooled-median treatment for the school-comparison conclusions. |
| **`traveltime`: recorded median within school × residence.** 11 gaps; cells 28–32. GP-R 19, GP-U 9, MS-R 25, MS-U 17 minutes. | School location and urban/rural residence plausibly distinguish journeys. The median reduces sensitivity to long trips. | All current gaps have recorded grouping keys; no fallback is needed here. This remains an estimated journey, not recovered information. Future inputs need an explicit fallback for missing or unseen groups. |
| **Six 1–5 ratings: each feature's overall median.** Cells 34–38. `famrel` 4, `freetime` 3, `goout` 3, `Dalc` 1, `Walc` 2, `health` 4. | The median respects ordering and avoids inventing a fractional mean response in this dataset. It provides a simple transparent baseline. | Concentrates answers at the middle/modal region and may weaken relationships. A median of an ordinal scale is not always an integer in general; these six observed medians are valid levels. Verify range, unchanged observations and sensitivity where consequential. |
| **Two missing addresses become urban; 15 remain `unknown`.** Cells 40–46; rows 384 and 394. | Among observed GP students choosing the school for proximity and travelling at most five minutes, all recorded addresses are urban. The rule uses an observed local pattern rather than assigning every missing address to the majority. | A short journey does not prove urban residence. This is a heuristic imputation, not confirmation of those students' addresses. Verify the matched group and compare leaving these two cases unknown. |
| **`Pstatus` and `sex`: missing becomes `U`.** Cells 48 and 52. 28 and 10 gaps. | Preserves uncertainty instead of inventing personal or family characteristics. | Meanings are column-specific: `U` means urban in `address`, but unknown here. Encoding and documentation must retain that distinction. |
| **`Medu`, `Fedu`, `Mjob`, `Fjob`, `reason`: missing becomes lowercase `unknown`.** Cell 48. | Other fields cannot reliably reconstruct a parent's occupation, education or school-choice reason. | Lowercase `unknown`, capitalized `Unknown` and `U` are different stored conventions. Match each column's actual values. Education `None` remains a valid level; `unknown` has no educational rank. |
| **`guardian`: overall recorded mode, mother.** Eight gaps; cell 56. | A simple typical-category imputation keeps the variable usable without inventing a complex rule from unrelated fields. | Eight replacements may be small overall but consequential in a small group. Their true guardians are not known. Preserve the mask and compare retaining unknown if this field distinguishes a profile. |
| **`school`: overall recorded mode, GP.** One gap; cells 70–72, raw row 325. | Keeps the student in school-based summaries under a simple stated rule. | The true school remains unknown. Even one case changes denominators and a small profile-school cell. Report that GP 423 includes one imputed school; compare excluding that case from school prevalence if material. |

### 3.4 Retain family size, preserve positive counts, estimate zeros and blanks

**Status:** implemented in cells 60–68. Retention and the definition excluding the student were supplied by the user; the source validity of the numerical correction remains unverified.

- Keep recorded positive sizes, including size 1 with parents together. Together parents do not establish that both parents share the student's household.
- Treat 57 zeros and 3 blanks as missing for imputation.
- Estimate from positive recorded sizes using parental-status medians: apart → 3; together → 5. Use the overall median 5 for unknown parental status.
- The prepared file contains 14 replacements of 3 and 46 replacements of 5.

**Defence:** retaining the feature preserves potentially useful family context. Grouped medians allow family size to differ with recorded parental status while preserving all positive observed counts.

**Qualification:** a recorded guardian does not prove co-residence or logically establish that zero is impossible. The statement in the notebook that zero is impossible is stronger than the evidence. The correction must be defended as an assumption under the adopted definition, not as recovered household truth. The selection of grouping variable is descriptive, not a validated missing-value model. Historical notes describing exclusion or a Pstatus-plus-guardian correction do not describe the current implementation.

**Verification:** preserve the raw mask; confirm that positive counts and row identity are unchanged; compare including, excluding or alternatively treating `famsize` in the broad school model. Seek the official feature definition before strengthening the claim.

## 4. Why shared `Unknown` and later imputation can coexist

**Current implementation:** the broad school model retains categorical unknown labels through one-hot encoding. Family modelling uses global recorded modes for `famsup` and `internet`; habits modelling uses the global recorded mode for `activities`; support modelling uses school-specific modes for five binary fields. See clustering cells 6 and 8.

These are explicit **model representations of a shared uncertain input**, not corrections establishing a student's true answer. Different choices are defensible when their scope and effect are reported. They also mean the four perspectives differ in preparation as well as features; model differences cannot be attributed solely to the algorithm.

### The school-specific method in the support reference

[School-support notebook](../notebooks/clustering/yassir_school_impact.ipynb), cell 12:

1. Exclude literal `Unknown` from each field's mode calculation.
2. Calculate the most common answer separately in GP and MS.
3. Replace only the unknown answers in the modelling copy.
4. Encode `yes=1` and `no=0`, then scale the model matrix.

This is **mode imputation, not mean or median imputation**. It applies to five selected binary features, not every variable. On the current prepared file:

| Feature | GP mode | GP answers filled | MS mode | MS answers filled |
|---|---|---:|---|---:|
| schoolsup | no | 18 | no | 12 |
| paid | no | 19 | no | 12 |
| activities | yes | 19 | no | 12 |
| higher | yes | 13 | yes | 8 |
| internet | yes | 3 | yes | 2 |

**Defence:** school-specific modes offer a simple binary representation that reflects observed school differences instead of assigning the same majority answer to every missing response.

**Qualification:** this assumes that unanswered responses follow the school's majority. It inflates majority categories, removes missingness information and treats imputed answers as certain. For `activities`, the rule itself assigns different answers by school. Excluding school from the feature list therefore does not make the entire pipeline independent of school. Existing school-conditioned study/travel fills have the same indirect-information issue.

**Latest recommendation, not a newly approved change:** retain unknown labels in shared preprocessing. Before choosing the broad school-model representation, compare retaining unknown, global recorded-mode filling and school-specific recorded-mode filling. For support modelling, document the existing school-mode assumption and assess its effect; it is not necessary to move it to the shared CSV merely because that model uses it.

**Sensitivity check still to perform:** hold the selected feature set, scaling and k fixed as far as the encoding allows; compare memberships with ARI, group sizes, original-unit profiles and within-school prevalence. Align groups by profiles or matched student memberships, not label numbers. If encoding changes dimensionality, state that it changes the model geometry too. Compare the substantive school conclusion, not just silhouette. Existing resampling checks do not substitute for this imputation comparison.

**Defence wording:** “The shared dataset preserves unanswered categorical responses. Each modelling section documents any additional imputation. School-specific mode filling is an assumption about the observed school population; we do not present imputed answers as recorded facts. The proposed sensitivity comparison has not yet been completed for the current broad model.”

## 5. Feature design and scaling

| Decision and source | Defence | Limitation and verification |
|---|---|---|
| **Exclude school and row ID from every pooled fit.** Clustering cells 4, 6 and 8. | The comparison asks whether profiles differ across schools; feeding the school label directly into clustering would partly build the answer into the groups. IDs have no substantive distance meaning. | School-conditioned imputation still introduces school information indirectly. State both facts, rather than claiming school has no influence anywhere in preparation. |
| **Exclude `reason` from broad school clustering.** Cell 6. | Keeps that perspective focused on student background and habits rather than an explanation of choosing a school, which is tied closely to the comparison label. | This is a scope choice, not proof the variable has no useful information. It still informs the address heuristic in shared preparation. |
| **Exclude all grades from the broad school model.** Cell 6. | Profiles are formed from background, habits and academic history; G3 can then describe how outcomes vary across those profiles rather than define their boundaries directly. | Prior failures remain an input. Inspecting G3 afterward is descriptive profiling, not independent predictive validation; past outcomes and grades remain related. |
| **Combine `Dalc` and `Walc` as `total_alc = Dalc + Walc`.** Cells 6 and 8. | Reduces double representation of correlated alcohol ratings and supplies one readable summary for the chosen perspectives. | This equally weighted sum of ordinal ratings is not a measured alcohol quantity or validated consumption scale. Different weekday/weekend patterns can have the same sum. Keep source fields for interpretation. |
| **Broad school model: 27 original features, 71 encoded columns.** Cell 6. | Replaces two alcohol fields with one score and excludes school, reason and all grades. The current matrix has 11 numerical features and 16 categorical features. | The older 28-feature/72-column model retained G3 and is superseded here. More encoded columns do not mean 71 independently measured student features. Verify selected columns and current observed categories. |
| **Numerical z-scores plus full, unscaled one-hot categorical indicators for school profiles.** Cell 6. | StandardScaler removes numerical units. Full one-hot encoding avoids imposing an order on nominal categories and retains unknown responses explicitly. | A mismatch in one categorical field contributes squared distance 2, regardless of its number of levels. Every numerical feature has unit variance, but this does not establish equal substantive weighting across all fields. Rare indicators are not individually standardized. Scaling choice shapes Euclidean similarity. |
| **`parent_edu`: maximum known parental-education level on 0–4; fill both-unknown cases with their school median.** Cell 6; family reference cells 28-29. | Represents the highest recorded educational resource in the family without counting two correlated parent fields separately. It can use one recorded parent when the other is unknown. | A maximum based on one parent can underestimate the true maximum; it does not establish equal household involvement. School-median filling introduces school information indirectly. The medians are GP 3 and MS 2; both affected students are GP, so their value remains 3, as under the previous overall-median rule. This update is recorded as approved in decisions.md. `None` maps to 0; unknown labels are not education levels. |
| **`home_support = famsup_binary + internet_binary`.** Cell 6. | Combines two available support indicators into a simple 0–2 summary and reduces a near-binary block structure. | Internet access and educational family support are different resources. The score weights them equally; a score of 1 can mean either resource. Keep component percentages available when recommending support. |
| **Family features: `parent_edu`, `home_support`, `famrel`; MinMax scaling.** Cell 6. | Focuses on family context and brings the three fields to a comparable range before Ward distances are calculated. Grades and failures are profiled afterward. | Equal ranges do not imply equal variances, influence or conceptual importance. The 1–5 relationship scale is treated numerically; broad ordinal spacing assumptions remain. |
| **Habits: log absences, going out, free time, combined alcohol, activities and capped study time; StandardScaler.** Cell 8. | These six inputs describe participation and routines. Z-scores balance their numerical variances; grades and prior failures remain outside the fit. | Standardizing binary activities can give rare answers substantial distance. Choosing k partly after seeing grade differences would make grades part of model selection even if not direct inputs; the main defence for four groups is descriptive detail and input profiles. |
| **Support: study time, absences, G3, free time, travel time and five binary answers; MinMax scaling.** Cell 8. | Connects academic state, engagement, aspirations and possible access barriers in one descriptive model. MinMax follows the source analysis and retains binary 0/1 meaning. | Equal ranges do not give equal weights: binary blocks can dominate continuous variables. G3 is an input, so lower grades are not independent validation or evidence of early-risk prediction. Schools can offer support around these features; they cannot directly set every student's circumstances or aspirations. |
| **Cap study time in habits and study/travel time in support at Q3 + 1.5×IQR; use `log1p(absences)`.** Cell 8. | Reduces leverage of long right tails without deleting students. `log1p` accommodates zeros. | Caps change distances and do not prove extreme values are errors. These treatments are model-specific, not shared changes to recorded measurements. Profile the original units; retain uncapped values for audit. The broad school model currently uses untransformed numerical z-scores. |

## 6. Algorithms, cluster count and robustness

### 6.1 Current retained models

| Perspective | Current retained choice and checks | Defence | Qualification |
|---|---|---|---|
| Broad school profiles | K-means k=5, seed 42, `n_init=20`; short k=2–6 comparison and separate-school k=5 fits. Cells 10–14. | Gives five readable input-based patterns while assigning all students. Centres make original-feature profiling straightforward. | Kept for detail, not as a metric optimum. Smaller k is more stable; the five-group solution has weak separation/stability and small school cells. A Ward school check is not implemented in the current integrated section; wider hierarchical comparisons exist in the exploratory school notebook. Do not claim that the final notebook shows a Ward confirmation it does not contain. |
| Family context | Ward hierarchical clustering, four groups; K-means k=4, seed 42, 10 starts as comparator. Cells 17 and 19. | Ward provides a visible hierarchy and interpretable education/support groups. Comparing an alternative partition checks whether the broad family pattern recurs. | The notebook acknowledges that K-means performs better on the reported diagnostics. Ward is a retained interpretive choice, not a demonstrated overall winner. Source family work primarily retains K-means; disclose the integration's change in emphasis. |
| Habits | K-means k=4, seed 42, 10 starts; Ward k=4 and K-means k=3 comparisons. Cells 22–25. | The user retained four groups because the additional study-time profile is useful to describe. The same-matrix Ward comparison checks whether patterns recur across methods. | Three groups are more stable under the current bootstrap procedure. Four groups should be defended as an interpretability trade-off, with cautious boundaries, especially for the high-study profile. |
| Support opportunities | K-means k=5, seed 42, 50 starts; Spectral k=4/30 neighbours, Ward k=5 and DBSCAN candidates. Cells 27–30. | Assigns all students and distinguishes activities/internet patterns plus an aspirations-related profile useful for a support conversation. | These are weak-to-moderate descriptive groups and method-dependent boundaries. The selected no-plans group does not include every student without higher-education plans. A cluster must not become the exclusive route to assistance. |

### 6.2 Evaluation choices and their defence

| Decision | Defence | Correct scope and verification |
|---|---|---|
| **Use silhouette alongside sizes, profiles, school cells and stability.** | Separation alone can favour broad partitions or exclude difficult students. Interpretability and coverage matter for a school-support question. | Silhouette does not establish useful educational types or a causal school effect. Compare alternatives on the same representation and population; do not rank the four perspectives directly by their silhouettes. |
| **Report cluster counts and within-school percentages.** | GP is larger; raw counts alone obscure relative prevalence. Each school's own total is the denominator. | Show both numerator and denominator, including the imputed-school case. Percentages should sum to 100 within a school for a full partition. Small cells require caution. |
| **School stability: 30 bootstrap refits for each candidate k; predict the full fixed matrix and calculate ARI.** Cell 10. | Measures sensitivity of fitted group assignments to resampling the students while holding representation fixed. | Uses replacement and repeated observations; it is conditional model stability, not full-pipeline or out-of-sample validation. Refit preprocessing within resamples if claiming pipeline stability. |
| **Family stability: 30 shared 80% subsamples without replacement; ARI on sampled students.** Cell 19. | Lets Ward and K-means be compared on the same sampled populations despite Ward lacking a native prediction method. | Differs from the school bootstrap. Numerical ARI values from the two procedures are not directly interchangeable. |
| **Habits stability: 100 bootstraps for k=3 and k=4, compared on sampled rows including repetitions.** Cell 24. | Shows the stability cost of retaining the additional study profile. | Duplicate sampled students contribute repeatedly to ARI. The RNG advances between k loops, so k=3 and k=4 do not use identical bootstrap draws. This is not the same protocol as the school or family checks. |
| **Spectral sensitivity: neighbours 10/20/30/50 and additional random seeds.** Cell 29. | A graph-based method can change with its neighbourhood definition; checking these settings tests dependence on that choice. | Agreement for tested settings does not establish stability under sampling, missing-value treatment or future cohorts. |
| **DBSCAN: show assigned coverage, noise, and assigned-only silhouette together.** Cell 29. | Density clustering can find compact cores while leaving students unassigned. Schools still need to account for those students. | A high score on non-noise students cannot alone establish superiority to an all-student partition. The notebook also scores K-means and Spectral on the same assigned subset and inspects who is in the noise. Keep noise in school population denominators. |
| **Keep separate-school fits secondary and use common scaling.** Cell 14. | Checks whether independently fitted within-school groups show recognisable input patterns on a shared numerical scale. | Each independent group's nearest pooled centre is a reference, not a one-to-one match or proof of identical clusters. Several groups can share a nearest reference. Cluster IDs have no cross-fit identity. |
| **Use stable IDs and membership cross-tabs to connect perspectives.** Cell 32. | Directly counts the same students rather than assuming similarly numbered clusters correspond. | Overlap is expected where inputs overlap. It is not independent validation, and students in multiple profiles must not be counted as separate people. |
| **Name groups from fitted input profiles.** Cells 12, 17, 22 and 27. | Names explain the observed distinguishing characteristics rather than arbitrary label integers. | Names simplify continuous, overlapping distributions. Check that the name fits its actual profile and avoid turning it into a permanent personal label. |
| **Treat other algorithms as explored alternatives rather than mandatory final models.** Exploratory references and course guidance. | Algorithm inclusion should serve the question and data. Wider school experiments include hierarchical, density, spectral, prototype and mixture approaches. | Course coverage does not require every method. SOM occupancy is not a student partition; GMM responsibilities are not FCM memberships or HDBSCAN strengths. Old experiment scores do not transfer to the revised matrix. RFM needs suitable dated interactions and a defensible value measure, which are not supplied by this static student table. |

## 7. Conclusions, support and communication

| Decision | Defence | Limitation and verification |
|---|---|---|
| **Say the schools share broad profiles in different proportions, rather than identical student types.** Clustering conclusion. | Reflects overlapping fitted patterns while allowing differences in prevalence and outcome distributions. | A pooled fit does not test equivalence. Separate fits, weak stability, imputation and small cells limit the strength of the conclusion. Avoid “no meaningful differences” unless meaningfulness is defined and tested. |
| **Describe outcome differences as associations.** All perspectives. | Observational cross-sectional data and descriptive clustering cannot identify the effect of school, family education, activities or aspirations. | G3 is outside the broad, family and habits fits but inside support fitting. Even outside the inputs, grade profiling is not causal evidence or validated prediction. |
| **Treat parental education and previous failures as context for support.** Family and final sections. | Schools cannot retroactively change parents' education or erase a student's history, but can ask about current needs. | Neither feature determines ability or should restrict opportunities. Higher parental education or a grade gap does not prove an individual needs or does not need help. |
| **Use original-unit profiles and distinguish observed from imputed answers.** | Teachers can interpret minutes, absence counts, grades and yes/no percentages more easily than standardized coordinates. | Original-unit tables may still contain shared imputations. Model-imputed binary percentages must be labelled; recorded-only percentages require a stated nonmissing denominator, while known-no counts divided by all students give a different quantity. |
| **Study planning and supportive attendance follow-up.** Proposed intervention, not evaluated. | Habit and prior-failure profiles suggest topics for conversations and potential demand for tutoring or planning support. | Confirm individual needs, offer access in both schools, and assess uptake, attendance and later progress through a phased rollout or credible comparison before claiming benefit. |
| **Optional pathways conversations.** Proposed intervention, not evaluated. | An aspirations-related group can prompt an offer to discuss university, vocational routes and student goals. | No university plan is not a deficiency. Aspirations did not demonstrably cause grades, and students outside the cluster should also be able to request guidance. Evaluate clarity and progress toward students' own goals. |
| **Internet and transport checks.** Proposed intervention, not evaluated. | Access patterns suggest checking whether connectivity, devices, study spaces or transport arrangements would help. | Recorded access and travel are proxies; some fields are imputed. Confirm current barriers before allocating support and compare access/attendance before attributing improvements to the offer. |
| **Dashboard remains separate from the clustering notebook.** Agreed current scope. | Keeps the statistical narrative concise while providing a separate practical communication component. | Existence of a dashboard or static figure does not establish that it uses current labels, matches the models, is reproducible or has been delivered. Validate feature version, IDs, filters, denominators, counts and labels against current outputs. |
| **Keep the final presentation focused on findings and limitations.** Agreed assignment direction. | A coherent question → evidence → support story is easier to assess than four pasted exploratory reports. | The official identification block still needs members' names and student numbers even though perspective headings should not use student names. Packaging and booking must be verified separately. |

## 8. Reproducibility and delivery decisions

- **Saved prepared data:** preprocessing writes `../data/processed/student_data_preprocessed.csv` from the notebook directory, with `student_row_id`. This creates an explicit handoff between cleaning and modelling. Its fixed relative path currently assumes the stated working directory; the clustering loader searches ancestors for the prepared file. Do not claim preprocessing runs unchanged from every folder.
- **Run order:** run exploration for recorded-data evidence; run preprocessing from `notebooks/` to generate the CSV; restart and run clustering top to bottom. Exploratory author notebooks are optional supplements, not required runtime stages.
- **Versions, seeds and data hashes:** clustering records library versions and uses seed 42 with explicit starts. Hashes identify the exact bytes of an input; a hash does not verify its correctness or establish that the models ran. Seeds support repeatability within an environment, not stability or exact cross-version equivalence.
- **Live outputs:** labels, diagnostics, profiles and figures in the integrated notebook are generated by its own estimators. Re-run after any data-treatment or feature change; saved source outputs and historical headline percentages cannot be reused as evidence for a new fit.
- **Isolated validation:** the appropriate acceptance test is a clean kernel with only the final notebook and necessary prepared data/runtime packages, followed by a full raw-to-prepared-to-clustering check. This documentation task inspected code and recomputed selected CSV facts; it did not execute either notebook end to end.
- **Delivery package:** the user intends exploration, preprocessing and clustering as the analytical notebook deliverables, with the practical outcome separate. The brief summary permits one notebook or a ZIP of notebooks. Confirm actual group number, identification, filenames, data/package instructions, practical-outcome packaging and current official instructions before hand-in. An internal filename is not the final submission name.
- **Presentation and defence:** the brief summary describes a maximum 10-minute presentation plus technical defence. This document does not verify a booking, submission or any later instructor clarification.
- **Source and method attribution:** use the supplied labs as the coding baseline, explain adaptations, cite external material and ensure every group member can explain the submitted work. Lab examples do not justify a project-specific k or threshold automatically.

## 9. Decisions needing the strongest defence before submission

1. **Count blanks → zero:** adopted, but source confirmation remains missing and the failure treatment affects most students.
2. **Family size zero → missing:** implemented, but a guardian alone does not establish the correction's truth.
3. **Two inferred urban addresses and one imputed school:** transparent heuristics, not verified recovered values.
4. **School-conditioned imputation:** already present and expanded in support modelling; its effect on the current broad school comparison needs a dedicated sensitivity check.
5. **Unknown treatment across perspectives:** document it beside each fit; retaining unknown in shared data and imputing a modelling copy is coherent, but a different preparation can contribute to different clusters.
6. **k=5 broad profiles and k=4 habits:** interpretability choices with explicit stability costs, not metric winners.
7. **Ward family emphasis:** explain why the hierarchy is useful while disclosing the stronger K-means diagnostics.
8. **Support G3 input and binary geometry:** avoid independent-validation or early-warning claims; check whether the binary variables dominate the solution.
9. **One final implementation and consistent communication:** current `clustering.ipynb` and `final_clustering_stan.ipynb` have different school features, family model emphasis and parental-education imputation rules (the latter still uses the overall median). Historical handoff and decision documents also describe older pipelines. Select and validate the submission version; do not combine headline percentages or dashboard labels across them.

These limitations do not require replacing every method. They require accurate claims, transparent assumptions and targeted checks where a different reasonable choice could change the educational conclusion.

## 10. Verification performed for this document

- Read the current preprocessing and integrated clustering source, the four analytical reference notebooks, project brief summary, course guidance and decision history.
- Recomputed raw and prepared shapes, raw missing counts, missingness affected-row counts, exact duplicates excluding the export index, literal education `None` counts, recorded study-time medians, binary global/school modes and replacement counts.
- Verified the processed identifier is unique, actual missing cells total zero, school counts are GP 423/MS 226, and processed grades equal the raw grades.
- Inspected code for all four matrices, retained fits, resampling procedures and cross-perspective alignment. Did not refit models, independently confirm their saved numerical metrics, refresh the dashboard or perform a fresh-kernel notebook run in this task.
- Created this guide and navigation/status references only. Analytical notebooks, data, model settings and existing user changes were preserved.

## Snapshot hashes

The following manifest identifies the files inspected for this guide. A change to a listed file is a reason to review the affected entries, rather than reuse this snapshot as current evidence.

| Inspected file | SHA-256 |
|---|---|
| `notebooks/exploration.ipynb` | `58fe2b41a8c75596c57119b3614d958081b886293680619811b00e614fe93608` |
| `notebooks/preprocessing.ipynb` | `9c5cc77462c47f3875717edafe5441fb53cb9be51e83d1e899a0c95ae7ebb229` |
| `notebooks/clustering.ipynb` | `b8bab93180ddc6b12154b9d9eb9d68ad9392352f52fcec0443a8c7e525e37576` |
| `notebooks/final_clustering_stan.ipynb` | `477e390e7d58f3d49aadcf9a31cc334474816893a7f7928a55cd19de100a5b52` |
| `notebooks/clustering/henrique_school_differences.ipynb` | `26a2a0231d92baa7ec5f392255f86b3b1b57ade66323942d572da05c1f70cdb0` |
| `notebooks/clustering/stan_family_context.ipynb` | `13dcbb99a1e5654a3df956714fa7ffe5c456c2c447e2c234a6a3466a585863a1` |
| `notebooks/clustering/alvaro_habits_performance.ipynb` | `30f27d14e2ddaebf9996ca78a39daafa93c19285da5790d0b9ed0cd5c2af5487` |
| `notebooks/clustering/yassir_school_impact.ipynb` | `13433efd26db8cc7e4afde5e7a27b70fc792c16d9aabc7e99be1f75ff57e7c6b` |
| `data/raw/student_data.csv` | `9cf24e9f0bd0022661c53c3280f639c4c7f3d9598d5d9944b90011565df9a7db` |
| `data/processed/student_data_preprocessed.csv` | `5233b4a5b576ad0e6e1e5487ae913874119dffc0f5929ce137b8db550b82475c` |
| `memory/decisions.md` | `0daee9c68bb950cc1e907c977e8227c75162d7340ffc13e25fbbc180bb645d26` |
| `docs/project-brief.md` | `ad57d43735be11335330e334645ba154d8859108b296bc688230b36b713a05fa` |
