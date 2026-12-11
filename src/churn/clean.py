"""Load the raw Telco churn CSV and fix its known data-quality issues.

The raw file is clean in most respects (no duplicate rows or customer IDs,
no NaNs as pandas reads it), but it has two quirks that silently break
analysis if left alone:

1. ``TotalCharges`` holds the string " " for 11 customers with ``tenure == 0``.
   Pandas therefore reads the whole column as text. These customers have not
   been billed yet, so their true total is 0, not "unknown". We set it to 0.0
   instead of dropping the rows or imputing a mean, which would invent money.
2. ``SeniorCitizen`` is coded 0/1 while every other yes/no column uses
   "No"/"Yes". We map it to "No"/"Yes" so all binary columns are handled the same way.

The target ``Churn`` is turned into a boolean so that ``.mean()`` gives the churn rate.

Usage:
    from churn.clean import load_clean
    df = load_clean()
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from churn.data import DEFAULT_DEST

NUMERIC_COLUMNS = ["tenure", "MonthlyCharges", "TotalCharges"]
ID_COLUMN = "customerID"
TARGET = "Churn"


def clean(raw: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy of the raw Telco data. The input is not modified."""
    df = raw.copy()

    total = pd.to_numeric(df["TotalCharges"].astype(str).str.strip(), errors="coerce")
    unbilled = total.isna() & df["tenure"].eq(0)
    if (total.isna() & ~unbilled).any():
        raise ValueError("TotalCharges is missing for customers with tenure > 0")
    df["TotalCharges"] = total.where(~unbilled, 0.0).astype(float)

    df["SeniorCitizen"] = df["SeniorCitizen"].map({0: "No", 1: "Yes"})
    df[TARGET] = df[TARGET].eq("Yes")

    if df[ID_COLUMN].duplicated().any():
        raise ValueError("Duplicate customer IDs in raw data")
    return df


def load_clean(path: Path = DEFAULT_DEST) -> pd.DataFrame:
    """Read the raw CSV from ``path`` and return the cleaned DataFrame."""
    return clean(pd.read_csv(path))
