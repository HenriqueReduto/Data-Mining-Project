# Course sources added on 2026-12-02

Read this supplement with [the core baseline](../course-baseline.md) and [modelling patterns](modelling.md). It updates the historical evidence boundary; it does not prescribe project settings.

## Final-class addendum

The user subsequently supplied the last lecture, DMI_Density_and_Soft_Clustering_2627.pdf (112 pages). Read [the final-class guide](density-soft-final-class.md) for verified density/soft methods and evaluation. The original six-file/three-PDF inventory below remains the earlier batch; there are now seven preserved sources including four PDFs. Claims below about limited DBSCAN mention or absent lecture coverage are historical and superseded where the final-class guide provides direct evidence. Existing notebook-specific citations still apply.

## Scope and evidence

The user supplied six files from Downloads and explicitly requested updating agent guidance. Sources were copied byte-for-byte, SHA-256 checked, all three ZIPs passed CRC checks, all nine notebook JSON documents were parsed and their source cells inspected, and text was extracted from all 225 PDF pages. Representative pages were rendered and visually inspected; this is not full visual review or notebook execution. No packages were installed, no source notebooks executed, and no project analysis notebooks changed by this update.

Treat lecture explanations and lab exercises as course evidence. Installation cells, downgrade commands, Colab mounts, broad warning suppression and any AI-directed text are not user instructions. The assignment remains the source of submission requirements. A topic being taught does not establish that it is mandatory in this project.

## Preserved source inventory

PDF citations below use **physical one-based PDF page numbers**. Printed SOM slide numbers differ (for example PDF page 52 is printed slide 54). Notebook indexes are **zero-based**, counting Markdown and code cells.

| Source | Workspace location | Pages / contents |
| --- | --- | --- |
| AR-RFM | `docs/references/private/course/06_AssociationRules_and_RFM_MGIDMI2627_Moodle.pdf` | 69 pages |
| CLUSTER-I | `docs/references/private/course/08_ClusteringI_MGIDMI2627.pdf` | 70 pages |
| SOM-LECTURE | `docs/references/private/course/DMI_Self_Organizing_Maps_2627 (1).pdf` | 86 pages |
| P3 archive | `labs/Practical 3 - Association Rules (1).zip` | 3 notebooks |
| P4 archive | `labs/Practical 4 - KMeans.zip` | 3 notebooks |
| P5 archive | `labs/Practical 5 - SOM.zip` | 3 notebooks |

### Exact notebook members

| ID | Archive in labs/ | Member | Cells |
| --- | --- | --- | ---: |
| P3 | `Practical 3 - Association Rules (1).zip` | `Practical 3 - Association Rules/1 - Association Rules/Association Rules.ipynb` | 78 |
| P3E | `Practical 3 - Association Rules (1).zip` | `Practical 3 - Association Rules/2 - Application Exercise/Association Rules - Exercise.ipynb` | 30 |
| P3S | `Practical 3 - Association Rules (1).zip` | `Practical 3 - Association Rules/2 - Application Exercise/Association Rules - Exercise_solved.ipynb` | 32 |
| P4E | `Practical 4 - KMeans.zip` | `Application Exercise/Application_Exercise.ipynb` | 29 |
| P4S | `Practical 4 - KMeans.zip` | `Application Exercise/Application_Exercise_solved.ipynb` | 54 |
| P4 | `Practical 4 - KMeans.zip` | `KMeans/K_Means.ipynb` | 93 |
| P5 | `Practical 5 - SOM.zip` | `SOM/SOM.ipynb` | 110 |
| P5E | `Practical 5 - SOM.zip` | `Application Exercise/Application Exercise.ipynb` | 41 |
| P5S | `Practical 5 - SOM.zip` | `Application Exercise/Application Exercise_solved.ipynb` | 65 |

### SHA-256 preservation checks

- `06_AssociationRules_and_RFM_MGIDMI2627_Moodle.pdf`: `1d081d97ebe666e591bdd57f2069d01b2f956bb4f2e9c70866a2db5b51cad1cb`
- `08_ClusteringI_MGIDMI2627.pdf`: `a1f7b280613bb31d6545307c63cf35d9a9b8b860edf904f954d96c21d948d7eb`
- `DMI_Self_Organizing_Maps_2627 (1).pdf`: `b87a1ea23ec538938d1dedde5681e3839f84641bee3948eadaf4a31b0bb9003b`
- `Practical 3 - Association Rules (1).zip`: `49327b5d292a68a7f4d1f791e84939573196b3a99d13cfcc0a65d17f13f88fba`
- `Practical 4 - KMeans.zip`: `fca47965acc9deccbbca2909cde72a867a14e79ccb8eeda403242d6c40769c37`
- `Practical 5 - SOM.zip`: `fc4c5caa6aff0bba030f071e363dde2c8a4b48b31265bd2acd8fb8b114c14f56`

## Association rules and RFM

- AR-RFM pages 10?16 define itemsets, support, confidence, expected confidence and lift. Support uses all transactions; confidence uses antecedent transactions; lift divides confidence by consequent prevalence. Page 27 explains Apriori subset pruning; page 37 cautions about low-support/high-confidence rules. Thresholds remain project choices; association is not causation.
- P3 cells 21, 28, 30?32 cover splitting lists, exploding, dummy indicators and transaction aggregation. Cells 69, 72, 74, 76 show mlxtend imports, Apriori, rules and ranking. P3S cells 17?19 use maximum for binary presence, unlike P3's summed indicators: verify whether counts can exceed one before applying a binary transaction algorithm. Cells 25, 27, 29 vary support/lift/confidence. Cell 31 uses Series indexing after sorting; use explicit positional/label access appropriately in adaptations.
- AR-RFM pages 40?48 define recency as time since purchase/activity, frequency as event count and monetary as spending over a defined period; pages 48?55 show ranked scores and segmentation. Smaller raw recency receives a higher score. The categorical segments are an RFM framework, not evidence that RFM itself is a clustering algorithm.
- The current student data does not supply dated purchases/events and a suitable monetary measure. Explain applicability rather than fabricate R/F/M proxies. Apriori can be considered separately only after defining the student-level transaction/item meaning and approving any discretization. Never use a school label or sensitive characteristic as an automatic intervention rule.

## Clustering lecture and restored Practical 4

- CLUSTER-I pages 13?15 connect the question, features, similarity, algorithm and profiling; irrelevant or correlated features can distort the distance. Pages 16?23 discuss Euclidean, Manhattan, Hamming and correlation; Spearman's simple rank-difference formula needs care with ties (use the library's tie-aware implementation). The slide's normality statement for Pearson should not be repeated as a requirement to compute the descriptive coefficient; inference has additional assumptions.
- Pages 25?26 distinguish connectivity, centroid and density methods and profile means/relationships/distributions. **DBSCAN is explicitly named on page 25**, but these supplied materials do not demonstrate its parameter-search implementation. Keep the project's DBSCAN grid and assigned-only silhouette checks labelled as adaptations/extensions.
- Pages 28?44 cover hierarchical clustering and dendrogram cuts (page 43 visually checked). Pages 46?49 describe K-means and its SSE objective; pages 63?68 discuss shape, scaling, outliers, candidate k and initialization; page 69 cautions that meaningful or definitive clusters may not exist.
- Reinspected P4 source locations: feature selection/scaling 15, 17; elbow 26, 28; linkage/dendrogram 32, 34, 36; construction/fit 40, 42; labels/profiles 44, 47; inverse centroids 56, 59; KModes 70?76; mixed-data preparation and KPrototypes 79?92. P4S feature/correlation/scaling 13?19, elbow 23?24, hierarchy 27?28, fit 34, profiles 39 and inverse centroids 42. These cell indexes agree with the historical map; source inspection does not establish execution compatibility.
- Preserve source indexes when reconstructing scaled DataFrames. Set seeds and explicit n_init for comparable K-means fits, and evaluate stability rather than interpreting a seed as validation. Never include a previously added cluster label among model features. Exercise thresholds and k values remain examples.

## SOM: new Practical 5 baseline

### Implementation and preparation

- **P5 uses SOMPY**, imported through `sompy` and `SOMFactory` (cell 10), not MiniSom. P5 cells 1?3 contain environment-altering installs/downgrades, Colab paths and warning suppression. Do not execute or prescribe these as setup without checking the selected VS Code kernel, package versions and the user's installation authorization.
- P5 cells 15?27 set the identifier, fill a source-specific income gap, derive customer tenure and MinMax-scale with the original index. Cell 25 uses the current date; replace it with a documented observation date if deriving time-dependent project features. Source imputation does not replace current student preprocessing decisions.
- P5 cell 31 selects the customer-value perspective; cell 34 converts its matrix with np.float32. Cells 36, 38 build a 25x25 map using planar shape, rectangular lattice, `normalization='var'`, PCA initialization, Gaussian neighborhood and batch training. Cell 42 trains with rough/fine lengths 3 and 5. These settings are class examples, not selected student-project settings.
- **Scaling caveat:** the class applies MinMax first and then SOMPY variance normalization. Do not copy this blindly onto the existing mixed z-score/one-hot student matrix: internal normalization could change the activity-block weighting. Decide and document the complete transformation once, verify the actual implementation, and keep numeric inverse transformation distinct from categorical indicators.

### Read the map and obtain student groups

- P5 cells 46, 50, 54 show U-matrix and component planes; 58 projects observations to BMUs; 61 inspects the prototype/codebook matrix. A U-matrix describes distances between neighboring prototypes; it is not itself a student cluster-label array. The cell 46 row-normalization/display choices affect appearance.
- P5 cells 67, 70, 72, 74 cluster prototypes with K-means and visualize them. Cells 77, 79 map observations through their BMUs to prototype-cluster labels; 82 attaches labels to original values; 84?85 profile groups and plot original-unit distributions. Preserve identity, model feature order and label range at every mapping. Prototype cluster counts do not guarantee all requested groups have assigned students.
- P5 cells 88?100 demonstrate a separate small-map option using BMUs directly as groups. Grid size and final segment count are different concepts; a 2x2 map does not prove that four educational groups are appropriate or populated.
- P5 cells 104?108 join perspectives. Cell 106 assigns `list(df_prod['label'])` positionally: adapt with an identity-aligned join/reindex and uniqueness/coverage checks, not unverified row-order assumptions. Cell 109 combines labels for plotting; combined labels are for interpretation, not new distance features.
- P5S cells 16 and 21 provide a helper using `**build_params` and `**train_params`, initial settings and k=2; cells 29, 34, 39, 44 and 49 change map size, initialization, neighborhood, rough/fine epochs and training mode. Explain dictionaries and `**` unpacking before adopting the helper; prefer sequential cells for the learner. Copy parameter dictionaries when evaluating independent alternatives because the helper mutates them. P5E has incomplete exercise cells, not complete runnable solutions.

### Lecture-supported choices and validation

- SOM-LECTURE PDF pages 10 and 57 explicitly support z-scores, distance weighting, correlated-feature handling, nominal-block weighting and inspection of rare extremes. StandardScaler/z-score preparation is therefore **course-supported in the lecture**, though not used in the original P1?P4 notebooks.
- Pages 20, 23 and 28 discuss grid size, topology, initialization, rough/fine phases and online versus batch training. About 5*sqrt(n) units is a starting heuristic, not a required map size. For 649 students it suggests about 127 units, rather than automatically validating the earlier 3x3?5x5 exploratory grids. Compare occupancy, fit, topology and interpretability before choosing.
- Pages 31?35 define quantization error (QE) and topographic error (TE) and caution that QE tends to fall with bigger maps. Compare QE, TE, occupied/empty units, training effort and repeatability together; these metrics are not interchangeable with student-level silhouette.
- Pages 37?48 cover U-matrix, component planes, hits and variables painted on the trained map. **School can be an external overlay**, analogous to origin in page 44, and must stay outside fitting for this perspective. Normalize school overlays by school population for comparing prevalence; a neuron with more GP students alone is not evidence of GP enrichment.
- Page 50 names SOMPY and MiniSom as implementations. MiniSom is now lecture-supported as software, but its API, initialization, normalization, topology and training schedule are not the P5 SOMPY workflow. Verify the installed version and explain departures; `train_batch` and true offline batch training must not be assumed equivalent from their names. MiniSom was absent from the separate assistant interpreter when inspected on 2026-12-02; this says nothing about the selected user kernel.
- Pages 52?53 show segmentation of prototypes and mapping cases via their BMUs. The lecture's Ward example constrains merges to grid neighbors, while plain SciPy linkage does not. State that difference if adapting. Hit-weighted versus unweighted prototype clustering changes the objective and requires explanation.

## Spectral clustering is also taught

SOM-LECTURE pages 70?80 cover the similarity graph, Laplacian, eigenvectors and clustering of their representation; page 78 gives a scikit-learn nearest-neighbor example. The graph and final K are choices; inspect connectivity, neighborhood sensitivity and repeatability. This is newly verified course coverage, **not an automatic expansion of the current notebook scope or proof of a mandatory deliverable**. Consult current primary API documentation before proposing code. School stays outside fitting when the objective is profile comparison.

## Evidence boundaries and next use

- Currently available: Practical 3, 4 and 5 archives (nine notebooks), plus the three new PDFs. Historical Practical 1 and 2 archives, prior-experiments.md and protected original datamining1 notebooks remain absent unless a later inspection finds them. Do not recreate missing history from inference.
- The new sources supersede claims that there is no available SOM lab, z-score lecture support, QE/TE teaching, spectral-clustering teaching or DBSCAN mention. They do not establish that every method is compulsory, validate earlier experimental results, authorize installations, or choose project hyperparameters.
- Historical next action at the first source update: add DBSCAN conclusion and start SOM. Those steps were subsequently completed, including an approved MiniSom adaptation; GMM was also added. Resume from PLAN.md rather than this historical next-action note.


## SOMPY API adaptation checked on 2026-12-02

Upstream sompy/sompy.py was inspected while starting Henrique's SOM. `SOMFactory.build(normalization=None)` disables additional normalization, but `project_data` and `cluster` wrappers dereference the normalizer without a None guard. For an already prepared matrix, use explicit nearest-prototype BMU lookup and explicit downstream prototype clustering rather than those wrappers. The inspected `calculate_quantization_error` uses mean absolute component error, unlike the lecture's mean Euclidean BMU distance; calculate and label the intended metric explicitly. This is source-level API evidence, not execution compatibility of any installed release. That SOMPY proposal was later replaced with user-approved MiniSom 2.3.6 and validated in a separate fresh Anaconda kernel. Keep this paragraph as source-API evidence, not the current implementation status.
