# Data

## Source

IBM Telco Customer Churn sample dataset, downloaded from IBM's public repository:
<https://github.com/IBM/telco-customer-churn-on-icp4d/blob/master/data/Telco-Customer-Churn.csv>

The file has 7,043 customers (one row each) and 21 columns, including the target `Churn`.
The download script checks its SHA-256 hash, so every run uses exactly the same file:

```
16320c9c1ec72448db59aa0a26a0b95401046bef5d02fd3aeb906448e3055e91
```

## Licence

This is IBM sample data, published for demonstration and learning. It is not covered by this
repository's MIT licence. See the source repository above for IBM's terms.

## Why raw data is not committed

- The data belongs to IBM, and redistributing it is not this repository's job.
- Data files make git history large and slow, and they can't be removed from history easily.
- A download script plus a checksum is reproducible: anyone gets the same bytes, and a changed
  upstream file is detected instead of silently changing the results.

## How to download

```bash
make data
```

or, with the virtual environment active:

```bash
python -m churn.data
```

The file is saved to `data/raw/telco_churn.csv`. Both `data/raw/` and `data/processed/` are
ignored by git.
