"""Offline tests for the dataset download. They never touch the network."""

import hashlib

import pytest

from churn import data

CONTENT = b"customerID,Churn\n0001-A,No\n"
CONTENT_SHA = hashlib.sha256(CONTENT).hexdigest()


class FakeResponse:
    def __init__(self, content: bytes):
        self.content = content

    def raise_for_status(self) -> None:
        pass


@pytest.fixture
def fake_get(monkeypatch):
    """Replace requests.get with a stub that records calls and returns CONTENT."""
    calls = []

    def _get(url, timeout):
        calls.append(url)
        return FakeResponse(CONTENT)

    monkeypatch.setattr(data.requests, "get", _get)
    return calls


def test_download_writes_file_when_hash_matches(tmp_path, fake_get):
    dest = tmp_path / "raw" / "telco.csv"

    result = data.download_telco(dest, url="https://example.invalid/x.csv", sha256=CONTENT_SHA)

    assert result == dest
    assert dest.read_bytes() == CONTENT
    assert len(fake_get) == 1


def test_hash_mismatch_raises_and_leaves_no_file(tmp_path, fake_get):
    dest = tmp_path / "telco.csv"

    with pytest.raises(ValueError, match="Checksum mismatch"):
        data.download_telco(dest, url="https://example.invalid/x.csv", sha256="0" * 64)

    assert list(tmp_path.iterdir()) == []


def test_existing_file_with_right_hash_is_not_downloaded(tmp_path, fake_get):
    dest = tmp_path / "telco.csv"
    dest.write_bytes(CONTENT)

    data.download_telco(dest, url="https://example.invalid/x.csv", sha256=CONTENT_SHA)

    assert fake_get == []


def test_existing_file_with_wrong_hash_is_replaced(tmp_path, fake_get):
    dest = tmp_path / "telco.csv"
    dest.write_bytes(b"corrupted")

    data.download_telco(dest, url="https://example.invalid/x.csv", sha256=CONTENT_SHA)

    assert len(fake_get) == 1
    assert dest.read_bytes() == CONTENT
