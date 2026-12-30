"""Tests for scripts/download_data.py. They never use the internet."""

import io
import urllib.error

import download_data
import pytest

RAW_DATA = download_data.RAW_FILE.read_bytes()


@pytest.fixture
def raw_file(tmp_path, monkeypatch):
    """Point the script to a temporary file, so the real data is safe."""
    path = tmp_path / "data" / "raw.csv"
    monkeypatch.setattr(download_data, "RAW_FILE", path)
    return path


def fake_download(monkeypatch, content):
    monkeypatch.setattr(download_data.urllib.request, "urlopen", lambda *args, **kwargs: io.BytesIO(content))


def test_real_file_is_correct():
    assert download_data.is_correct(RAW_DATA)


def test_one_changed_value_is_found():
    changed = RAW_DATA.replace(b"Female", b"female", 1)
    assert not download_data.is_correct(changed)


def test_correct_download_is_saved(raw_file, monkeypatch):
    fake_download(monkeypatch, RAW_DATA)
    assert download_data.main() == 0
    assert raw_file.read_bytes() == RAW_DATA


def test_wrong_download_is_not_saved(raw_file, monkeypatch):
    fake_download(monkeypatch, b"customerID,Churn\n1,Yes\n")
    assert download_data.main() == 1
    assert not raw_file.exists()


def test_no_internet_is_reported(raw_file, monkeypatch, capsys):
    def no_internet(*args, **kwargs):
        raise urllib.error.URLError("no internet")

    monkeypatch.setattr(download_data.urllib.request, "urlopen", no_internet)
    assert download_data.main() == 1
    assert "FAIL: the download did not work" in capsys.readouterr().out
    assert not raw_file.exists()


def test_damaged_file_does_not_crash():
    assert not download_data.is_correct(b"\xff\xfe\r\x00" + RAW_DATA)


def test_wrong_existing_file_is_reported_and_kept(raw_file):
    raw_file.parent.mkdir()
    raw_file.write_bytes(b"customerID,Churn\n1,Yes\n")
    assert download_data.main() == 1
    assert raw_file.read_bytes() == b"customerID,Churn\n1,Yes\n"
