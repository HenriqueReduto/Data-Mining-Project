# Decision history

Edited 18 December 2026 to retain the decisions that led to the current final notebooks. Repeated entries are merged; superseded model settings and intermediate result tables are omitted. Dates refer to the original decisions where recorded. The [unabridged earlier log](decisions-history-before-2026-12-18.md) is retained for provenance.

## 10–12 November — Project approach and notebook structure

Use Jupyter notebooks in VS Code and follow the supplied class notebooks: small sequential cells, explicit pandas operations and English explanations. Teach the Python code through short user attempts and reviews; provide complete solutions when requested. Direct notebook edits require an explicit request, and consequential methodological choices remain with the user/group.

Preserve supplied data, original notebooks and labs, and exclude the archived Loop component as a source. Separate exploration from preprocessing so analysis of recorded values is distinguishable from treatment decisions. Select a dashboard as the Knowledge in Action outcome; defer its detailed scope and technology.

## 11–15 November — Missing values and recorded observations

**Count blanks become zero.** Replace missing failures and absences with 0, reconfirmed by the user on 12 November. Neither feature has recorded zeros, which motivated interpreting blanks as no occurrences. This remains an assumption without source confirmation.

**Use grouped medians for durations.** Fill missing study time with the student's school median and missing travel time with the school/address median. These groups have different recorded durations, and medians limit the effect of long right tails. Calculate the medians before filling missing school/address. Preserve recorded duration values, including zeros and high values, in the shared cleaned data.

**Keep unknown answers identifiable.** Fill missing yes/no and parental education answers with an unknown category rather than guessing their answers. Preserve the valid education category `None`, distinct from a blank. Use `U` for unknown sex and parental status; avoid that unknown code for address because `U` already means urban. Fill the six rating features with their individual medians and the single missing school with the mode, GP.

The revamped preprocessing notebook later standardises these labels: `Unknown` for parental education, lowercase `unknown` for yes/no answers and other nominal fields, and `U` for sex/Pstatus. It also retains missing guardian as `unknown`, replacing the earlier mode treatment.

## 17 November — Retain family size

Reverse the earlier exclusion of famsize after the user's report of professor feedback. The user defines family size as excluding the student. Preserve every positive recorded size, including 1: parental status, guardian and parental education do not establish household membership or justify changing a positive count.

Evaluate zero/missing family sizes separately. The grouped-median correction remained provisional at this decision. The current preprocessing notebook implements it by treating 57 zeros as missing and filling these plus 3 blanks with medians of positive sizes by recorded parental status (apart: 3; together: 5), with overall median 5 for missing status. Implementation does not resolve the historical uncertainty about the correction assumption.

## 24 November and 15 December — Make the code explainable

Begin each logical code block with a short English purpose comment. For longer blocks, add comments before meaningful selections, calculations, transformations, loops, plots and checks. Keep the Markdown introduction above each notebook code step.

For the project defence, prefer explicit feature roles, named intermediate variables, ordinary loops, short cells and visible model fitting. Keep detailed coding-source references in project notes rather than crowding the analytical narrative.

## 2–15 December — Feature construction and model preparation

**Combine related measures.** Use Dalc + Walc as one alcohol-rating score; it is not measured alcohol consumption. Summarise parental education as the higher known level across the two parents. On 15 December, the user specified the within-school median of this derived score when both parental levels are unknown.

**Separate shared unknowns from model estimates.** On 15 December, the user specified within-school modes for unknown categorical answers used in the focused models. Keep unknown categories in the shared cleaned data and estimate responses only during model preparation. School therefore influences clustering indirectly through imputation even though it is excluded from the model matrices.

**Standardise distances.** Replace the earlier MinMax preparation with StandardScaler for numerical/ordered inputs while keeping binary answers at 0/1 and expanding nominal categories into indicators. Retain upper-IQR caps for study and travel time in model copies and original minutes in profile tables. Habits also uses log(1 + absences) to reduce the influence of large counts.

## 16 December — Focus the analysis on three perspectives

Move from the earlier broad school/family/activities/impact comparisons to Background, Support and Habits, separating academic history, access to help and routines. Keep school and grades outside the clustering matrices. Use grades and school composition for interpretation after fitting, rather than choosing counts from final grades.

Keep Background as separate context and combine the other two labels for planning; crossing all three creates many small groups. Profiles organise conversations, while individual recorded answers determine which offers make sense.

Consolidate the feature revisions as follows:

- **Background:** age, failures, nursery, address, highest parental education and Pstatus. Add age as context for prior failures and retain Pstatus as a living-arrangement indicator. Leave parental occupations out: the recorded sensitivity checks did not justify their additional indicators.
- **Support:** internet, capped travel time, famrel, famsup, famsize, schoolsup and paid. Move paid lessons here because they describe extra academic help; their absence alone does not establish a financial barrier.
- **Habits:** summed alcohol ratings, capped study time, freetime, goout, log-transformed absences and activities.

Exclude reason because residence and travel describe current constraints more directly. Leave health, romantic status and higher education plans outside the selected fits; sex and guardian do not directly identify help needed or received. The resulting models use 19 inputs derived from 21 source variables.

**Select 3/4/4 groups.** Retain K-Means with seed 42 and 20 starts: three Background groups, four Support groups and four Habits groups. Compare with Ward for Background/Support and Spectral Clustering for Habits. Three Background groups prioritise reproducibility across samples; four Habits groups preserve distinct attendance, intensive-study, limited-free-time and socialising patterns even where smaller solutions are more stable. Four Support groups distinguish household size, relationship ratings and longer journeys.

Compare candidate counts using separation, resampling stability and profile meaning. The current implementation tests 2–8 groups and uses 20 samples of 80% of students with preparation held fixed. This measures conditional stability, not full-pipeline or prospective validation. Do not equate silhouette alone with overall superiority; supplementary density comparisons must also account for coverage and noise. The numerical-only GMM decision remains applicable if that supplementary experiment is revisited.

Combine the four Support and four Habits labels into 16 planning combinations. Because binary responses contribute little to some profiles, return to each student's reported answers before proposing support.

## 17 December — Rename Support to Access

Rename the perspective to **Access** to describe barriers and available help more clearly. Preserve model inputs, treatments and settings; internal `support_*` identifiers need not change. The three perspectives are now Background, Access and Habits.

## 18 December — Adopt the revamped final notebook sequence

The user confirmed the three notebooks in `notebooks/final/`:

1. `01_data_preprocessing.ipynb` prepares the raw data and saves `data/processed/student_data_clean.csv`, retaining `student_row_id`. The new filename avoids conflict with the older `student_data_preprocessed.csv`.
2. `02_data_exploration.ipynb` is blank for now and will analyse patterns and correlations after preprocessing.
3. `03_final_clustering.ipynb` contains the clustering part and already reads the new clean CSV.

This sequence supersedes the older notebook paths and the earlier arrangement in which exploration loaded raw data independently. Raw observations remain available inside 01 for preservation checks. The final solution retains positive family sizes, unknown labels in the shared CSV, original grades and durations, and the 3/4/4 Background–Access–Habits design.

## 18 December — Include grade differences throughout exploration

At the user's request, add **Calculated features for analysis** before associations in 02. Use `G2_difference = G2 - G1` and `G3_difference = G3 - (G1 + G2) / 2`, alongside G1, G2 and G3 throughout correlations and thematic comparisons. Positive/zero/negative values describe higher/unchanged/lower grades relative to each formula's comparison. The final difference is not G3 minus G2 and does not specify how G3 was calculated. Keep both in the analysis copy without changing the CSV. These are signed differences, not statistical variances; the user corrected the proposed variable names before implementation. Continue presenting exploration independently of later modelling choices.

For comparisons with other features, the user subsequently requested replacing grade-comparison tables with two separate figures: G1/G2/G3 together and G2_difference/G3_difference together. Retain the contextual frequency and non-grade relationship tables. Use grouped boxplots for categorical/discrete features and scatterplots for durations/counts, with a zero reference for differences and school-specific views where relevant.

The user later approved reducing repetitive grade plots. Keep the association overview for all features, detailed comparisons for age/sex, failures, highest parental education, study time, absences and activities, and selected academic comparisons for internet and school support. Retain school-specific views where they reveal different patterns. Keep school choice, household context, nursery, occupations, travel context, health and romantic status concise rather than repeating outcome figures. Study/absence difference associations remain in the overview without a second scatterplot figure. This is a presentation choice based on the question and added insight, not a correlation threshold for discarding variables or evidence of independence.

The user subsequently restricted Section 3.2 to age only. Removed its sex-based plots and routine table; sex remains covered in the categorical overview.

## 18 December — Keep unknown categories visible in exploration

The user rejected excluding unknowns from the descriptive analysis. Retain them as explicit groups in tables and as response categories in Cramér's V, without guessing their answers. Preserve raw CSV codes; in the table copy, display sex/Pstatus U as unknown while address U remains urban. Education/aspiration tables include unknown education and unknown plans, with percentages using each full group. Ordered correlations cannot rank unknown education, so those calculations still use available ordered pairs. The user left the existing grade-plot handling in place and subsequently requested removing all Unknowns annotations from plots; correlation charts must have no unknown-count labels. This supersedes the earlier known-only categorical and table comparisons and the earlier plot-count annotation preference. No change to 01 or 03 was requested.

## 19 December — Separate model analysis from educational interpretation

The user requested a new notebook following 03's Background–Access–Habits structure, below 100 cells. Preserve the existing features, preparation, K-Means settings, counts 3/4/4 and original cluster names. Compare K-Prototypes across perspectives, keep Ward for Background/Access and Spectral for Habits, and add brief DBSCAN/HDBSCAN comparisons with coverage and noise. Report all predeclared density settings rather than filtering to the K-Means count. Include cluster-level overlap, neighbouring-count cross-tabs, post-fit grades and both signed grade differences, and school counts/within-school percentages. Keep the original 03 unchanged. The new draft contains statistical profiles and methodological findings; support recommendations and educational interpretation belong in a later 04 notebook. The retained names do not establish unmeasured individual circumstances. The user subsequently specified `access`/`access_*` for internal code identifiers in the new notebook; preserve recorded column names such as `famsup`/`schoolsup` and the original cluster-name strings.

## 19 December ? Use Cao initialization for K-Prototypes

The user explicitly replaced Huang with Cao in the new clustering-analysis notebook. Apply this to both the full fit and sample refits. Keep existing features, final K-Means counts/names, starts and sampling budgets unchanged. Cao follows the inspected Practical 4 implementation; it is not claimed to be theoretically optimal for this dataset. Updated comparison evidence is in `clustering-analysis-2026-12-19.md`.

## 19 December — Self-contained references in the clustering-analysis notebook

The user decided that `notebooks/final/03_clustering_analysis.ipynb` may mention only `01_data_preprocessing.ipynb` and `02_data_exploration.ipynb`. No other notebook may be named or implied: no previous/reference 03, no "source notebook", no later interpretation notebook. Write its text so it stands on its own, without wording that only makes sense relative to an earlier version (for example "existing", "remain", "preserved").

The user also decided that this notebook must not cite course material: no Practicals, labs, lecture PDFs or links to `memory/course-reference/`. Implementation references (kmodes, scikit-learn) may remain. This is an explicit user override of the general `AGENTS.md` rule to cite externally sourced methods, scoped to this notebook only; course mappings remain in memory notes for the group's own use.

## 19 December — Access codes and the corrected A1 name

The user set the Access codes to **A1–A4** (not SX or AX). A1's name is corrected from "No Support Constrains" to **"A1 No Support Constraints"**; the other ten cluster names are unchanged. Memberships and the 3/4/4 counts are unaffected. Each perspective has a naming-conclusion cell explaining every name from its profile means, including the rule used to assign it.

## 19 December — Streamline the clustering notebook and explain names

The user approved applying all six planned changes: Cao in full/sample K-Prototypes
fits; Access codes A1–A4 (see the entry above); remove all DBSCAN/HDBSCAN
sections and dependencies; remove previous-03 references from the notebook; remove
local-versus-pooled clustering/ARI while keeping school counts and shares; and explain
every cluster name using observed profile statistics. Keep final features, memberships
and counts 3/4/4. Naming explanations qualify unsupported implications in retained names
without introducing interventions, which remain deferred to the interpretation notebook.
Spectral remains the Habits alternative; the Ward test did not authorise replacement.

## 19 December — Practical outcome in 04_interpretation

The user narrowed 04 to the analysis that precedes an interactive dashboard of cluster profiles and key indicators. The new-student assignment tool and the capacity simulation were removed. 04 keeps the profile interpretation, the Access × Habits combinations and the support decision framework (B3 at enrolment, then a grade review when the latest grade is below 10), and adds per-profile indicator tables. No interactive packages are installed; building the dashboard will need an approved install.

At the user's request, 04 compares B3 with a simple failures flag. Every B3 student has a prior failure; the flag (failures ≥ 1, 98 students) includes 23 students outside B3, 10 of whom finished below 10. The flag is almost as precise (48.0% versus 49.3% finishing below 10) and reaches more of the 100 (47 versus 37). The framework still uses B3; whether to switch its first step to the failures flag is open for the group.

The user applied the 03_clustering_analysis reference rules to 04: mention only 01, 02 and 03_clustering_analysis, never 03_final_clustering (its section-4 findings are recomputed in 04), and cite no course material. Implementation references (scikit-learn, SciPy) are allowed.
