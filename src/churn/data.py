"""Download the IBM Telco Customer Churn dataset and verify its checksum.

Raw data is never committed to git. Instead, this module downloads a fixed
copy from IBM's public repository and checks its SHA-256 hash, so every run
of the project starts from exactly the same bytes.

Usage:
    python -m churn.data
"""

from __future__ import annotations

import hashlib
import os
import tempfile
from pathlib import Path

import requests

DEFAULT_URL = (
    "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/"
    "master/data/Telco-Customer-Churn.csv"
)
EXPECTED_SHA256 = "16320c9c1ec72448db59aa0a26a0b95401046bef5d02fd3aeb906448e3055e91"
DEFAULT_DEST = Path("data/raw/telco_churn.csv")
TIMEOUT_SECONDS = 30


def sha256_of(path: Path) -> str:
    """Return the hex SHA-256 digest of a file, read in chunks."""
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download_telco(
    dest: Path = DEFAULT_DEST,
    url: str = DEFAULT_URL,
    sha256: str | None = EXPECTED_SHA256,
) -> Path:
    """Download the dataset to ``dest`` and verify it.

    If ``dest`` already exists and its hash matches, nothing is downloaded.
    The file is written to a temporary file first and moved into place only
    after the hash check passes, so a failed or corrupted download never
    leaves a partial file at ``dest``.

    Raises:
        ValueError: if the downloaded content does not match ``sha256``.
        requests.HTTPError: if the server returns an error status.
    """
    dest = Path(dest)
    if dest.exists() and (sha256 is None or sha256_of(dest) == sha256):
        return dest

    response = requests.get(url, timeout=TIMEOUT_SECONDS)
    response.raise_for_status()
    content = response.content

    actual = hashlib.sha256(content).hexdigest()
    if sha256 is not None and actual != sha256:
        raise ValueError(f"Checksum mismatch for {url}: expected {sha256}, got {actual}")

    dest.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=dest.parent, prefix=dest.name, suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(content)
        os.replace(tmp_name, dest)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise
    return dest


if __name__ == "__main__":
    path = download_telco()
    print(f"Dataset ready at {path} (sha256 {sha256_of(path)})")
