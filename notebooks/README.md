# Notebooks

Notebooks are numbered in the order they are meant to be read.

| Notebook | Purpose |
| --- | --- |
| `01_eda.ipynb` | Exploratory analysis and data-quality checks |
| `02_baseline.ipynb` | Churn definition, leakage review and a baseline logistic regression |
| `03_models.ipynb` | Gradient-boosted models and class-imbalance approaches |
| `04_evaluation.ipynb` | PR-AUC, recall at top-k, lift/gain, calibration and threshold selection |
| `05_explainability.ipynb` | SHAP explanations and fairness checks across customer groups |

Reusable code belongs in `src/churn/`; notebooks import it rather than define it.

**Rule:** clear outputs before commit. `make setup` installs `nbstripout` as a git filter,
which strips outputs automatically when a notebook is staged.
