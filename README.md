# Cardiometabolic Disease Prediction: APRAU 2026/27

**Machine Learning assignment** for the course *Aprendizagem Automática* (APRAU), MEI, ISEP, 2026/2027.

## Overview

This project applies classical machine learning methods to a clinical dataset of **2,000 patient records** derived from a cardiometabolic disease screening program. The dataset contains demographic, anthropometric, lifestyle, and laboratory biomarker features, with two target variables:

- `target_class`: categorical diagnosis label (classification task)
- `target_regression`: continuous laboratory biomarker (regression task)

## Project Structure

```
Projeto/
├── APRAU_Groups_26_27_v24out.pdf         # List of groups
├── Entrega1/                             # 1st delivery (2/11)
│   ├── Trabalho_APRAU_2026_27_step1.pdf  # Assignment specification (step 1)
│   ├── APRAU_DEN_D_*.zip                 # Submitted package
│   └── Apresentacoes/                    # Presentation/defense schedule
├── Entrega2/                             # 2nd delivery (20/12, to be confirmed)
│   └── Trabalho_APRAU_2026_27_step1_e_setp2.pdf  # Assignment specification (steps 1 + 2)
├── .github/                              # CI workflow, repo checks and CODEOWNERS
├── notebooks/
│   ├── aprau_grupo18.ipynb               # Main project notebook (all tasks)
│   ├── dataset_grupo_18.csv              # Dataset (2000 patient records, excluded from VCS)
│   ├── dataset_grupo_18_cleaned.csv      # Cleaned dataset exported by the notebook
│   └── cache/q_learning_avaliacoes.json  # Section 10: CV of every subset the Q-learning agent visited
│                                         # (about 1.5 h to recompute; only used if the data, pool, models
│                                         # and CV are the same, checked by a signature)
├── requirements.txt
└── README.md
```

## Tasks

### 1. Exploratory Data Analysis (EDA)
- Descriptive statistics
- Univariate analysis (distribution of individual features)
- Bivariate analysis (correlations between features and target variables)
- Identification and removal of uninformative, constant, or redundant features
- Multicollinearity assessment via VIF
- Data treatment and export of cleaned dataset

### 2. Regression: predicting `target_regression`
- **Simple Linear Regression**: single feature selection and evaluation
- **Multiple Linear Regression**: feature combination exploration
- Evaluation: R², MAE, RMSE (holdout method)

### 3. Classification: predicting `target_class`
- Methods: **Logistic Regression** and **Discriminant Analysis (LDA)**
- Resampling strategies:
  - Holdout
  - Stratified Cross-Validation (k=5 and k=10)
  - Leave-One-Out Cross-Validation (LOOCV)
  - Bootstrap (OOB estimate)
- Analysis of how variance is affected by each resampling method

### 4. Feature Selection
- Regularization methods: **Ridge** (L2), **Lasso** (L1), and **Elastic Net** (L1+L2)
- Automatic hyperparameter tuning via cross-validation (`RidgeCV`, `LassoCV`, `ElasticNetCV`)
- Post-selection VIF analysis
- Comparison between full-feature and reduced-feature models
- Discussion of impact on classification performance

## Dataset Features

| Category | Features |
|---|---|
| Demographics | `age`, `age_normalized`, `age_level`, `gender`, `education_level`, `employment_status` |
| Anthropometric | `bmi`, `bmi_level` |
| Lifestyle | `smoking`, `physical_activity`, `stress_level`, `sleep_hours`, `alcohol_intake`, `salt_intake`, `sugar_consumption`, `family_history` |
| Blood Pressure | `systolic_bp`, `diastolic_bp`, `blood_pressure`, `systolic_index` |
| Lipid Profile | `cholesterol`, `triglycerides`, `hdl`, `ldl`, `low_hdl_cholesterol`, `high_ldl_cholesterol`, `ldl_alternative` |
| Clinical Biomarkers | `heart_rate`, `HbA1c_level`, `crp_level`, `homocysteine_level`, `calcium_baseline`, `plasma_value` |
| Targets | `target_class`, `target_regression` |

## Deadlines

| Submission | Date | Weight |
|---|---|---|
| Intermediate | 2 November 2026 | 25% of final grade |
| Final | 20 December 2026 | 45% of final grade |

> Individual defense accounts for **70% of the project grade**.

## Requirements

Python 3.11 with the versions pinned in `requirements.txt` (the group's Anaconda environment): numpy 1.24.3, pandas 2.0.3, matplotlib 3.7.2, seaborn 0.12.2, scikit-learn 1.3.0, scipy 1.11.1, statsmodels 0.14.0 and pygam 0.12.0. Install with:

```bash
pip install -r requirements.txt
```

## Continuous Integration and merge rules

Every pull request to `master` runs the workflow in `.github/workflows/ci.yml`:

1. **checks**: every notebook is a valid `.ipynb`, there are no merge conflict markers, and there are no en dashes, em dashes, middle dots or minus signs in the tracked text files (run locally with `python .github/scripts/check_repo.py`).
2. **notebook**: installs `requirements.txt`, takes the dataset from the Entrega 1 zip and runs the whole notebook (Restart & Run All). The executed notebook is attached to the run as the `notebook-executado` artifact, so reviewers can see the outputs without running it.
   The notebook only runs when something that can change its result changed since the last commit where this check passed: a code cell, `requirements.txt`, the dataset zip, the section 10 cache (`notebooks/cache`) or the CI files. A commit that only changes markdown or outputs (for example, rewriting conclusions) passes in under a minute. After a merge, the push to `master` does not run the notebook again, because the branch had to be up to date and the same code already passed in the pull request. A manual run (`workflow_dispatch`) always runs it. The decision is made by `.github/scripts/notebook_needed.py`, and the reason is shown in the run summary.

`master` is protected: changes go in through pull requests, both checks must pass, the branch must be up to date with `master`, and the repository owner (`.github/CODEOWNERS`) must approve.

## Group

ISEP | MEI | APRAU | 2026/2027 | Group 18
