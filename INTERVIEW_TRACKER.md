# AI/ML Interview Readiness — Master Cluster Tracker

> **Single Source of Truth:** Every new chat session reads this file first (`1 Cluster Lab = 1 Fresh Conversation`). Do **not** merge or split clusters ad-hoc during study sessions.

---

## Status Legend
- ⬜ **Not Started**
- 🟡 **In Progress** (Revision & Lab generated, solving underway)
- 🔄 **Ready for Viva** (All black-box tests passing, awaiting Interview Viva)
- ✅ **Completed** (Passed tests + 3-question Staff-ML Viva)

---

## Quick Model × Thinking-Level Routing Guide

| Workflow Phase | Recommended Model | Thinking Level |
| :--- | :--- | :---: |
| **Quick API doubts, tracker edits, Kaggle scouting** | `Gemini 4 Hydrogen` *(or `Carbon`)* | **Low** |
| **`revision.md` generation + Dual-Save HTML/SVG visuals** | `Gemini 4 Carbon` | **Medium** |
| **Cluster Lab + Subagent `.tests/` generation (`"Start <ID>"`)** | `Gemini 4 Carbon` or `Claude Sonnet 5.5` | **Medium** *(High for math-heavy scratch ML)* |
| **End-of-Cluster Code Audit + Mock Interview (`"Review & Viva me"`)** | `Claude Opus` or `Gemini 4 Neon` | **High** |

---

## Weak-Spot Ledger (Spaced Repetition & Deliberate Regression)

> **How this works:** At the end of every Viva, the reviewer logs any subtle hesitation or edge-case miss here. When generating subsequent Cluster Labs, `datawars-project-gen` injects **1 milestone (~15–20% of the lab)** targeting an `Active` entry below until you nail it cleanly twice.

| ID | Logged In | Concept / Blind Spot | Target Re-Test Cluster | Status |
| :--- | :--- | :--- | :--- | :--- |
| *—* | *None yet* | *Ledger initialized — first entries will appear after `NP-C1` Viva.* | *—* | *—* |

---

## Track 1: NumPy for ML & Live Coding (`NumPy/`)
*Practice Medium: **`.py` + `pytest`** (trains CoderPad/Karat vectorized function coding without notebook global-state crutches).*

### Revision Modules (`NumPy/Module_XX_.../revision.md`)
- `M01` Array Fundamentals, Dtype Precision, Views vs Copies, **Strides & `C`/`F` Contiguity**
- `M02` Indexing, Slicing, Boolean Masking, `np.where`, Mixed Fancy+Slice Copy Rules
- `M03` Reshaping, `ravel` vs `flatten`, Axis Expansion/Squeezing, Stacking & Splitting
- `M04` Vectorized Math/Stats, Axis Reductions, **Numerical Stability (Log-Sum-Exp) & `NaN`-Safe Ops (`isnan`, `nanmean`)**
- `M05` Broadcasting Mechanics, `keepdims=True`, `np.newaxis`, Shape Debugging (`broadcast_shapes`)
- `M06` Linear Algebra (`@`, `matmul`, `solve` vs `inv`, Norms, Eigendecomposition, SVD, **`np.einsum`**)
- `M07` Modern Randomness (`np.random.default_rng`, Multi-Worker Seed Pitfalls, Distributions & Bootstrapping)
- `M08` Vectorization & Memory Performance (`O(N²)` Broadcast RAM Blowups vs `@` Trick, Contiguous Buffers)
- `M09` Sorting, `argsort`, Binary Search (`searchsorted`), `O(N)` Top-K (`argpartition`), Set Ops
- `M10` Core ML Primitives in Pure NumPy (Scaling, One-Hot, Stable Softmax/BCE, Confusion Matrix, Batching)

### Merged Cluster Labs (`NumPy/Labs/`)
| Cluster ID | Merged Modules | Format | Core Interview Failure Mode / Scenario Anchor | Revision | Lab & Tests | Viva | Status |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **`NP-C1`** | `M01 + M02 + M03` | `.py` | **Zero-Copy Buffer Corruption & Stride Contiguity:** Multi-sensor 3D stream slicing, sentinel masking without mutating raw buffers, tensor reshaping for model batch input. | ⬜ | ⬜ | ⬜ | ⬜ |
| **`NP-C2`** | `M04 + M05 + M07 + M09` | `.py` | **Silent Broadcast Shape Bugs, `NaN` Poisoning & `O(N)` Top-K:** Batched feature normalization with missing sentinels, reproducible Monte-Carlo scoring, `argpartition` reranking without full sort. | ⬜ | ⬜ | ⬜ | ⬜ |
| **`NP-C3`** | `M06 + M08 + M10` | `.py` | **`float32` Softmax Overflow & `O(N²D)` RAM Explosion:** Memory-efficient pairwise distances via `@`, `np.einsum` batched attention/contractions, numerically stable forward+loss step. | ⬜ | ⬜ | ⬜ | ⬜ |

---

## Track 2: Pandas 3.x & Analytical Wrangling (`Pandas/`)
*Practice Medium: **`.ipynb` + black-box `check()`** using real messy Kaggle datasets (plus generated multi-table star schemas).*

### Revision Modules (`Pandas/Module_XX_.../revision.md`)
- `M01` Series/DataFrame Internals, **Pandas 3.x Copy-on-Write (CoW) & PyArrow String/Nullable Dtypes**
- `M02` Messy I/O (`read_csv`, `read_parquet`, JSONL, encodings, `chunksize`)
- `M03` Selection (`loc`/`iloc`, boolean masks, `query`, `isin`, `select_dtypes`)
- `M04` Domain-Driven Data Cleaning (MCAR/MAR imputation, `to_numeric(errors='coerce')`, deduplication, IQR/clip)
- `M05` `.str` & Regex Feature Extraction
- `M06` Column Derivation (`assign`, `np.select`, `cut`/`qcut`, `rank`, method chaining)
- `M07` Split-Apply-Combine (`groupby`, named `agg`, **`transform` vs `agg`**, `filter`, `size` vs `count`)
- `M08` Relational Joins (`merge`, **`validate='one_to_many'`**, `indicator=True`, **`merge_asof` point-in-time joins**)
- `M09` Reshaping (`pivot_table`, `melt`, `stack`/`unstack`, `crosstab`, MultiIndex flattening)
- `M10` DateTime & Time-Series Indexing (`.dt`, timezones, `resample`, `Timedelta`)
- `M11` Window & Lag Engineering (`shift`, `rolling`, `expanding`, `ewm`, **Zero-Lookahead Leakage Rule**)
- `M12` Essential MultiIndex Navigation & Flattening *(compact)*
- `M14` Memory & Execution Performance (`category` dtype, Arrow memory footprint, vectorization over `.apply(axis=1)`)
*(Note: Legacy `M13 Pandas .plot()` omitted — covered cleanly in EDA.)*

### Merged Cluster Labs (`Pandas/Labs/`)
| Cluster ID | Merged Modules | Format | Core Interview Failure Mode / Scenario Anchor | Revision | Lab & Tests | Viva | Status |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **`PD-C1`** | `M01 + M02 + M03 + M04` | `.ipynb` | **Silent Type Coercion & Skewed Imputation Bias:** Ingesting corrupted multi-source exports, CoW semantics, domain-justified group imputation vs global mean. | ⬜ | ⬜ | ⬜ | ⬜ |
| **`PD-C2`** | `M05 + M06 + M07` | `.ipynb` | **Row-Loop `.apply` Bottlenecks & Group Broadcast Alignment:** Regex log/entity extraction, customer cohort KPIs, row-aligned group features via `transform`. | ⬜ | ⬜ | ⬜ | ⬜ |
| **`PD-C3`** | `M08 + M09 + M12` | `.ipynb` | **Cartesian Join Explosion (`many_to_many` Bug) & Wide/Long Tidy Traps:** Star-schema enrichment with orphan keys, `validate` guards, unpivoting messy reports into ML feature matrices. | ⬜ | ⬜ | ⬜ | ⬜ |
| **`PD-C4`** | `M10 + M11 + M14` | `.ipynb` | **Temporal Lookahead Leakage & Memory Optimization:** Point-in-time feature joins (`merge_asof`), shifted rolling/EWM indicators (`shift(1).rolling()`), 80%+ RAM reduction on 100K+ rows. | ⬜ | ⬜ | ⬜ | ⬜ |

---

## Track 3: Mathematical Foundations for ML (`Math_for_ML/`)
*Modular `revision.md` with **Dual-Save `SVG + Interactive HTML` playgrounds**, paired with **4 Computational Verification Labs** across Linear Algebra, Calculus, and Statistics/Probability.*

### Revision Sub-Tracks
- **`Linear_Algebra/`** (`M01` Vectors/Norms/Cosine · `M02` Matrices/Inverse/Det · `M03` Linear Systems/Rank/Least Squares · `M04` Subspaces/Projections · `M05` Eigenvalues/PSD · `M06` SVD & Eckart-Young · `M07` Distances & Mahalanobis · `M08` Conditioning & Matrix Calculus Shapes)
- **`Calculus/`** (`M01` Partial Derivatives & Gradients · `M02` Chain Rule, Jacobians & Computation Graphs · `M03` SGD, Momentum & Adam Dynamics · `M04` Convexity, Hessians & Loss Conditioning · `M05` Probability Integrals & Log-Likelihood)
- **`Statistics_Probability/`** (`M01` Descriptive Stats & Bessel's Correction · `M02` Distributions & CLT · `M03` Conditional Prob & Bayes · `M04` Sampling, Bias, SE & MLE · `M05` Hypothesis Testing, Power & Multiple Testing · `M06` Covariance, Pearson vs Spearman & VIF · `M07` Entropy, Cross-Entropy & KL Divergence · `M08` Bayesian Updating & MAP = Regularization)

### Merged Computational Labs (`Math_for_ML/Labs/`)
| Cluster ID | Scope | Format | Core Interview Failure Mode / Scenario Anchor | Revision | Lab & Tests | Viva | Status |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **`MATH-C1`** | `LinAlg M01–M08` | `.py` | **Ill-Conditioned Matrices & `inv(XᵀX)` Collapse:** Implementing SVD-based PCA & pseudoinverse least-squares vs unstable Normal Equation under multicollinearity; Mahalanobis outlier scoring. | ⬜ | ⬜ | ⬜ | ⬜ |
| **`MATH-C2`** | `Calculus M01–M04` | `.py` | **Vanishing/Exploding Gradients & Analytical Gradient Bugs:** Hand-deriving & vectorizing 2-layer MLP + Softmax/BCE backward pass, verified against a finite-difference numerical gradient checker; SGD vs Momentum vs Adam on an elongated Hessian valley. | ⬜ | ⬜ | ⬜ | ⬜ |
| **`MATH-C3`** | `Stats M01–M06` | `.ipynb` | **Peeking, Underpowered A/B Tests & Simpson's Paradox:** Designing & Auditing a product A/B experiment (sample size/power calculation, paired/welch/chi2 tests, Bonferroni/FDR multiple-testing correction, subgroup confounding). | ⬜ | ⬜ | ⬜ | ⬜ |
| **`MATH-C4`** | `Stats M07–M08 + Calc M05` | `.py` | **MLE Overfitting vs MAP Priors & Divergence Asymmetry:** Implementing MLE vs Gaussian/Laplace MAP estimators, empirical Entropy/KL/Cross-Entropy drift detector (`D_KL(P||Q) != D_KL(Q||P)`). | ⬜ | ⬜ | ⬜ | ⬜ |

---

## Track 4: Visualization Reference, EDA & Feature Engineering (`EDA_and_FE/`)
*`Matplotlib` & `Seaborn` remain **compact Revision-Only cheat-sheets** (no standalone plotting drills); real plotting is practiced directly inside `EDA` & `Model_Evaluation_Tuning`.*

### Revision Sub-Tracks
- **`Visualization_Ref/`**: Compact `matplotlib_ref.md` (OOP `fig, ax`, GridSpec/mosaic, diagnostic overlays) + `seaborn_ref.md` (Axes- vs Figure-level, distributions, categorical spread, heatmaps).
- **`EDA/`** (`M01` First Contact & Granularity · `M02` Missingness MCAR/MAR/MNAR & Quality · `M03` Univariate Numerical · `M04` Cardinality & Imbalance · `M05` Bivariate & Simpson's Paradox · `M06` Multivariate & VIF · `M07` Outliers & Leakage Hunting · `M08` EDA-to-Modeling Spec)
- **`Feature_Engineering/`** (`M01` Simple/KNN/MICE Imputation + `MissingIndicator` · `M02` OHE, Ordinal & Cross-Fitted `TargetEncoder` · `M03` Standard/Robust/Power Scaling · `M04` Interactions, Binning & Group Features · `M05` Winsorization/Log Transforms · `M06` Filter/Wrapper/Embedded Selection · `M07` PCA/TruncatedSVD · `M08` Leakage-Proof `Pipeline` & `ColumnTransformer`)

### Merged Cluster Labs (`EDA_and_FE/Labs/`)
| Cluster ID | Merged Modules | Format | Core Interview Failure Mode / Scenario Anchor | Revision | Lab & Tests | Viva | Status |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **`EDA-C1`** | `EDA M01–M08` (Tabular/Churn or Credit) | `.ipynb` | **Hidden Target Leakage & Subgroup Reversal:** Auditing a real dirty Kaggle dataset—catching disguised post-event leakage columns, quantifying MNAR missingness, and producing a defensible preprocessing contract. | ⬜ | ⬜ | ⬜ | ⬜ |
| **`EDA-C2`** | `EDA M01–M08` (Temporal/Grouped Domain) | `.ipynb` | **Entity Overlap & Non-Stationarity:** Investigating multi-entity time-ordered data, distribution shift across time windows, and outlier keep-vs-cap judgment. | ⬜ | ⬜ | ⬜ | ⬜ |
| **`FE-C1`** | `FE M01–M05` | `.py` | **Fit-on-Full-Data Leakage & High-Cardinality Overfitting:** Custom `BaseEstimator` + `TransformerMixin` transformers (out-of-fold target encoding, Winsorizer, ratio/cyclical-time features) passing strict train/test isolation tests. | ⬜ | ⬜ | ⬜ | ⬜ |
| **`FE-C2`** | `FE M06–M08` | `.py` | **Production `ColumnTransformer` + `Pipeline` Serialization:** End-to-end mixed-type pipeline (`set_output(transform="pandas")`, unseen test categories, `MissingIndicator`, feature selection inside CV folds, `joblib` round-trip). | ⬜ | ⬜ | ⬜ | ⬜ |

---

## Track 5: Classical Machine Learning & Model Evaluation (`Classical_ML/`)
*Combines **"Implement From Scratch in Pure NumPy (`.py`)"** (for live ML coding interviews) with **"Applied Sklearn / GBDT / Diagnostics (`.ipynb`)"** (for practical case-study & system rounds).*

### Revision Sub-Tracks
- **`Supervised_Learning/`** (`M01` Bias-Variance & Estimator API · `M02` Linear/Ridge/Lasso/ElasticNet · `M03` Logistic Regression & Log-Odds · `M04` KNN & Curse of Dimensionality · `M05` Naive Bayes & Laplace Smoothing · `M06` Decision Trees, Gini/Entropy & `ccp_alpha` · `M07` Bagging, Random Forest & OOB · `M08` Gradient Boosting, XGBoost, LightGBM & CatBoost · `M09` SVM & Kernel Trick · `M10` Algorithm Selection & Baselines)
- **`Unsupervised_Learning/`** (`M01` Unsupervised Framing · `M02` K-Means++ · `M03` Hierarchical, DBSCAN & HDBSCAN · `M04` GMM & EM Algorithm · `M05` PCA & `TruncatedSVD` · `M06` t-SNE vs UMAP Traps · `M07` Isolation Forest & LOF Anomaly Detection · `M08` Internal/External Clustering Metrics)
- **`Model_Evaluation_Tuning/`** (`M01` `StratifiedKFold`, `GroupKFold`, `TimeSeriesSplit` & Leakage · `M02` Learning/Validation Curves & Probability Calibration · `M03` Severe Class Imbalance, PR-AUC & Cost-Sensitive Thresholding · `M04` Randomized/Halving/Optuna Tuning & Nested CV · `M05` Regularization Unified View · `M06` Permutation Importance, PDP/ICE & SHAP · `M07` Paired Statistical Model Comparison · `M08` Drift & Deployment Readiness)

### Merged Cluster Labs (`Classical_ML/Labs/`)
| Cluster ID | Scope | Format | Core Interview Failure Mode / Scenario Anchor | Revision | Lab & Tests | Viva | Status |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **`ML-C1`** | *From-Scratch Linear, Ridge & Logistic Regression + KNN* (`SL M01–M04`) | `.py` | **Live ML Coding Round #1:** Clean OOP `fit`/`predict`/`predict_proba` in pure NumPy (vectorized mini-batch SGD, L2 penalty excluding bias term, numerically stable sigmoid/BCE, vectorized KNN tie-breaking) validated against Sklearn parity tests. | ⬜ | ⬜ | ⬜ | ⬜ |
| **`ML-C2`** | *From-Scratch Decision Tree & Naive Bayes* (`SL M05–M06`) | `.py` | **Live ML Coding Round #2:** Recursive CART binary splitter (Gini/Information Gain, `max_depth`, `min_samples_split`) + log-space Multinomial Naive Bayes with Laplace smoothing (preventing underflow on long documents). | ⬜ | ⬜ | ⬜ | ⬜ |
| **`ML-C3`** | *Applied Ensembles: RF vs XGBoost vs LightGBM* (`SL M07–M10`) | `.ipynb` | **Tabular GBDT Mastery & Baseline Discipline:** Benchmarking `Dummy` -> `Logistic` -> `RandomForest` (OOB) -> `LightGBM`/`XGBoost` (early stopping, native categoricals/NaNs) on a real Kaggle dataset. | ⬜ | ⬜ | ⬜ | ⬜ |
| **`ML-C4`** | *From-Scratch K-Means++ & Applied Unsupervised Pipeline* (`UL M01–M08`) | `.py` + `.ipynb` | **Live ML Coding Round #3 + Unsupervised Judgment:** Vectorized `KMeans` (`kmeans++` init, empty-cluster edge case) in `.py`, plus a Kaggle segmentation/anomaly notebook comparing K-Means vs DBSCAN vs GMM (BIC) & Isolation Forest. | ⬜ | ⬜ | ⬜ | ⬜ |
| **`MET-C1`** | *Leakage-Free CV, Imbalance & Calibration* (`MET M01–M03`) | `.ipynb` | **The 99% Accuracy Illusion & Group Leakage:** Fraud/clinical dataset (~1% positive class, repeated entity IDs)—enforcing `GroupKFold`/`TimeSeriesSplit`, optimizing business-cost F-beta/PR-AUC thresholds, and calibrating `predict_proba`. | ⬜ | ⬜ | ⬜ | ⬜ |
| **`MET-C2`** | *Optuna Tuning, Nested CV, SHAP & Statistical Sign-Off* (`MET M04–M08`) | `.ipynb` | **Validation Overfitting & Black-Box Debugging:** Nested CV + Optuna tuning over a full `Pipeline`, SHAP global/local waterfall audit uncovering a spurious feature, and paired statistical test before model sign-off. | ⬜ | ⬜ | ⬜ | ⬜ |

---

## Track 6: PyTorch, Deep Learning & Modern AI Engineering (`Modern_AI/`)
*Bridges Classical ML into modern AI/ML Engineer job requirements.*

### Revision Modules & Merged Labs (`Modern_AI/`)
| Cluster ID | Modules Covered | Format | Core Interview Failure Mode / Scenario Anchor | Revision | Lab & Tests | Viva | Status |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **`AI-C1`** | `M01` PyTorch Tensors/Autograd · `M02` `Dataset`/`DataLoader`, `nn.Module`, Training/Eval Loop (`no_grad`, `zero_grad`, mixed precision, gradient clipping) | `.py` | **Silent PyTorch Training Bugs:** Debugging & building a custom tabular/sequence `nn.Module` + `DataLoader` collate pipeline (catching missing `model.eval()`, leaked graph retention, broadcasting loss mismatch (`(B, 1)` vs `(B,)`!), and `BCEWithLogitsLoss` vs `BCELoss`). | ⬜ | ⬜ | ⬜ | ⬜ |
| **`AI-C2`** | `M03` Embeddings, Scaled Dot-Product & Multi-Head Causal Self-Attention · `M04` LoRA / Fine-Tuning Mechanics | `.py` | **Live DL Coding Round:** Implementing causal Multi-Head Self-Attention (masking `-inf` *before* Softmax, head splitting/merging, scaling by `1/sqrt(d_k)`) + a drop-in `LoRALinear` layer (`W + (alpha/r) * B @ A`, freezing base weights). | ⬜ | ⬜ | ⬜ | ⬜ |
| **`AI-C3`** | `M05` Vector Retrieval, Hybrid Search, Reranking & RAG Evaluation Metrics (`Recall@K`, MRR, NDCG, Faithfulness) | `.py` | **AI Engineer System Coding:** Building a local hybrid retrieval + chunking + reranking evaluation harness with exact `Recall@K`, `MRR`, and `NDCG@K` test suites. | ⬜ | ⬜ | ⬜ | ⬜ |

---

## Appendix: The 4 Deterministic Module-Merging Rules (For Future Tracks)

Whenever onboarding a new track (e.g., `SQL_Analytics`, `ML_System_Design`, `Reinforcement_Learning`), group modules into Cluster Labs **once** upfront using these four strict gates:
1. **Standalone Whole-Task Floor:** If a module cannot support an authentic `input -> pipeline -> deliverable` problem without trivial filler drills ("create zeros", "print `.info()`"), it **must** merge forward.
2. **Producer -> Consumer Coupling:** Merge modules whose outputs immediately feed one another in production (because 80% of bugs happen at step boundaries).
3. **Cognitive Load Ceiling:** Cap each cluster at **~15–18 core primitives** and **1 primary mental-model shift** (~30–45 min solve time, 4–6 milestones).
4. **Execution Medium Match:** Never mix `.py` algorithmic builds, `.ipynb` visual investigations, and `Revision-Only` reference topics inside the same lab unless explicitly split into companion deliverables.
