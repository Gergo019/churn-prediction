import pandas as pd
import pytest

from churn.clean import clean


def make_raw(**overrides):
    rows = {
        "customerID": ["a", "b", "c"],
        "SeniorCitizen": [0, 1, 0],
        "tenure": [0, 5, 10],
        "MonthlyCharges": [20.0, 50.0, 70.0],
        "TotalCharges": [" ", "250.5", "700"],
        "Churn": ["No", "Yes", "No"],
    }
    rows.update(overrides)
    return pd.DataFrame(rows)


def test_blank_total_charges_for_new_customers_become_zero():
    df = clean(make_raw())
    assert df["TotalCharges"].tolist() == [0.0, 250.5, 700.0]
    assert df["TotalCharges"].dtype == float


def test_blank_total_charges_with_tenure_raises():
    with pytest.raises(ValueError, match="tenure > 0"):
        clean(make_raw(TotalCharges=["10", " ", "700"]))


def test_senior_citizen_and_target_are_recoded():
    df = clean(make_raw())
    assert df["SeniorCitizen"].tolist() == ["No", "Yes", "No"]
    assert df["Churn"].tolist() == [False, True, False]


def test_duplicate_ids_raise():
    with pytest.raises(ValueError, match="Duplicate"):
        clean(make_raw(customerID=["a", "a", "c"]))


def test_input_is_not_modified():
    raw = make_raw()
    clean(raw)
    assert raw["TotalCharges"].tolist() == [" ", "250.5", "700"]
