# Telecom churn prediction

Predicting which telecom customers are likely to leave, and deciding whom a retention campaign
should contact.

## Problem

A telecom operator loses revenue every time a customer cancels, and keeping a customer is usually
cheaper than winning a new one. A retention team can only contact a limited number of customers
each month, so the useful question is not "who might churn?" but "if we can call only the top
k customers, how many of the real churners do we reach, and is the campaign worth its cost?".
This project therefore focuses on ranking quality and recall at a limited budget (PR-AUC,
recall at top-k, lift), well-calibrated probabilities, and a threshold chosen from a simple
cost/benefit model rather than the default 0.5.

## Status

**Phase 0: repository setup.** Workflow, CI, data download and project skeleton are in place.
No analysis yet.

## Project structure

```
churn-prediction/
├── data/               # README only; raw data is downloaded, never committed
├── docs/devlog.md      # what was done and why, newest first
├── notebooks/          # numbered analysis notebooks (01_eda ... 05_explainability)
├── reports/figures/    # charts used in this README
├── src/churn/          # reusable code (data download; features, training, evaluation to come)
├── tests/              # pytest suite, runs offline
├── CHANGELOG.md
├── CONTRIBUTING.md     # branch, commit and PR rules
├── Makefile
└── pyproject.toml
```

## How to run

Requires Python 3.11+ and `make` (macOS or Linux).

```bash
make setup   # create .venv and install the package with dev tools
make data    # download the IBM Telco dataset and verify its checksum
make test    # run the tests
```

Run `make` on its own to list all targets.

## Planned approach

1. Exploratory analysis and data-quality checks
2. Churn definition, prediction window and leakage review
3. Baseline logistic regression, then a gradient-boosted model (LightGBM or XGBoost)
4. Class-imbalance handling, comparing several approaches
5. Evaluation: PR-AUC, recall at top-k, lift/gain charts, calibration
6. Threshold selection from a cost/benefit model of a retention campaign
7. SHAP explainability and a fairness check across customer groups
8. Survival analysis comparison (Cox model)
9. Production-minded extras: MLflow tracking, a drift-monitoring sketch, a FastAPI scoring endpoint

## Results

To be filled in per phase.

## Data

IBM Telco Customer Churn sample dataset (7,043 customers, 21 columns). See
[data/README.md](data/README.md) for the source, licence note and checksum.

## Licence

Code is released under the [MIT licence](LICENSE). The dataset is IBM sample data and is not
covered by this licence.
