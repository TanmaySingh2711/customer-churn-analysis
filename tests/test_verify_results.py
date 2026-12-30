"""Tests for scripts/verify_results.py."""

import pytest
import verify_results


@pytest.fixture(autouse=True)
def empty_results(monkeypatch):
    """The script collects results in a list, so every test starts with a new one."""
    monkeypatch.setattr(verify_results, "results", [])


@pytest.mark.parametrize(
    ("months", "group"),
    [(0, "0-12"), (12, "0-12"), (13, "13-24"), (24, "13-24"), (25, "25-48"), (48, "25-48"), (49, "49-72")],
)
def test_tenure_group_limits(months, group):
    assert verify_results.tenure_group(months) == group


def test_chi_square_without_relationship():
    statistic, cramers_v = verify_results.chi_square({"A": (10, 5), "B": (20, 10)})
    assert statistic == pytest.approx(0)
    assert cramers_v == pytest.approx(0)


def test_chi_square_with_perfect_relationship():
    statistic, cramers_v = verify_results.chi_square({"A": (10, 10), "B": (10, 0)})
    assert statistic == pytest.approx(20)
    assert cramers_v == pytest.approx(1)


def test_count_groups_can_skip_customers_without_internet():
    rows = [
        {"internet_service": "DSL", "tech_support": "No", "churn_flag": 1},
        {"internet_service": "DSL", "tech_support": "No", "churn_flag": 0},
        {"internet_service": "No", "tech_support": "No internet service", "churn_flag": 0},
    ]
    assert verify_results.count_groups(rows, ["tech_support"], internet_only=True) == {("No",): (2, 1)}


def test_real_files_pass():
    assert verify_results.main() == 0


def test_one_wrong_value_in_the_clean_file_fails(tmp_path, monkeypatch):
    text = verify_results.CLEAN_FILE.read_text(encoding="utf-8")
    changed_file = tmp_path / "churn_clean.csv"
    changed_file.write_text(text.replace("Female", "Male", 1), encoding="utf-8")
    monkeypatch.setattr(verify_results, "CLEAN_FILE", changed_file)
    assert verify_results.main() == 1
