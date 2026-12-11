# Decisions log

Decisions that shape the analysis, with the reason and the alternatives considered. Newest first.

## 2026-12-11, #4: Phase 1 (EDA)

**D1. Blank `TotalCharges` set to 0, not dropped or imputed.**
All 11 blanks belong to customers with `tenure == 0`, who have not been billed yet, so the true value is 0.
Dropping would remove exactly the newest customers; mean imputation would invent a bill.
`churn.clean` raises if a blank appears with `tenure > 0`.

**D2. Evaluate with PR-AUC and recall at top-k, and use stratified splits.**
The churn rate is 26.5%. Accuracy rewards predicting "no churn" for everyone (73.5%).
A retention team can only contact a limited number of customers, so ranking quality at the top matters most.

**D3. Keep `TotalCharges` despite 0.83 correlation with `tenure`.**
It is collinear, not leaking. It matters for reading linear coefficients, not for tree models.
Revisit in Phase 2 if the logistic regression coefficients become unstable.

**D4. Keep `tenure`, and document its leakage risk rather than remove it.**
The data is a snapshot without dates, so for churners `tenure` may partly encode when they left.
It cannot be verified here. In production the fix is features at a cutoff date and a churn label in the following window.

**D5. Treat "No internet service" / "No phone service" as redundant levels, to be handled at encoding time (Phase 2).**
