"""Recalculate the main results from the raw CSV and compare them with churn_clean.csv.

This script uses only the Python standard library, so it is a separate check of the Pandas work.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path
from statistics import median, quantiles

DATA = Path(__file__).resolve().parents[1] / "data"
RAW_FILE = DATA / "raw" / "Telco-Customer-Churn.csv"
CLEAN_FILE = DATA / "processed" / "churn_clean.csv"

# Clean column name: raw column name
COLUMNS = {
    "customer_id": "customerID",
    "gender": "gender",
    "senior_citizen": "SeniorCitizen",
    "partner": "Partner",
    "dependents": "Dependents",
    "tenure": "tenure",
    "phone_service": "PhoneService",
    "multiple_lines": "MultipleLines",
    "internet_service": "InternetService",
    "online_security": "OnlineSecurity",
    "online_backup": "OnlineBackup",
    "device_protection": "DeviceProtection",
    "tech_support": "TechSupport",
    "streaming_tv": "StreamingTV",
    "streaming_movies": "StreamingMovies",
    "contract": "Contract",
    "paperless_billing": "PaperlessBilling",
    "payment_method": "PaymentMethod",
    "monthly_charges": "MonthlyCharges",
    "total_charges": "TotalCharges",
    "churn": "Churn",
}
ADDONS = [
    "online_security",
    "online_backup",
    "device_protection",
    "tech_support",
    "streaming_tv",
    "streaming_movies",
]
NUMBERS = ["tenure", "monthly_charges", "total_charges", "churn_flag", "addon_count"]

# Churn rates calculated separately by the reviewer
EXPECTED_RATES = {
    ("contract", "Month-to-month"): 42.71,
    ("contract", "One year"): 11.27,
    ("contract", "Two year"): 2.83,
    ("internet_service", "Fiber optic"): 41.89,
    ("internet_service", "DSL"): 18.96,
    ("internet_service", "No"): 7.40,
    ("tenure_group", "0-12"): 47.44,
    ("tenure_group", "13-24"): 28.71,
    ("tenure_group", "25-48"): 20.39,
    ("tenure_group", "49-72"): 9.51,
    ("payment_method", "Electronic check"): 45.29,
    ("payment_method", "Mailed check"): 19.11,
    ("payment_method", "Bank transfer (automatic)"): 16.71,
    ("payment_method", "Credit card (automatic)"): 15.24,
    ("paperless_billing", "Yes"): 33.57,
    ("paperless_billing", "No"): 16.33,
    ("senior_citizen", "Yes"): 41.68,
    ("senior_citizen", "No"): 23.61,
    ("gender", "Female"): 26.92,
    ("gender", "Male"): 26.16,
    ("tech_support", "No"): 41.64,
    ("tech_support", "Yes"): 15.17,
    ("online_security", "No"): 41.77,
    ("online_security", "Yes"): 14.61,
}
# Chi-square statistic and Cramer's V, calculated separately by the reviewer
EXPECTED_TESTS = {
    "contract": (1184.60, 0.410),
    "internet_service": (732.31, 0.322),
    "payment_method": (648.14, 0.303),
    "online_security": (435.06, 0.281),
    "tech_support": (415.47, 0.274),
    "paperless_billing": (259.16, 0.192),
    "dependents": (189.94, 0.164),
    "senior_citizen": (160.35, 0.151),
    "partner": (159.41, 0.150),
    "gender": (0.52, 0.009),
}
# Every table in the analysis: grouping columns, and whether it uses internet customers only
TABLES = [
    (["contract"], False),
    (["tenure_group"], False),
    (["tenure"], False),
    (["charge_group"], False),
    (["internet_service"], False),
    (["payment_method"], False),
    (["payment_type"], False),
    (["contract", "payment_method"], False),
    (["paperless_billing"], False),
    (["gender"], False),
    (["senior_citizen"], False),
    (["partner"], False),
    (["dependents"], False),
    (["contract", "tenure_group", "internet_service"], False),
    (["addon_count"], True),
] + [([addon], True) for addon in ADDONS]

results = []


def check(name, passed, detail=""):
    """Print one PASS or FAIL line and remember the result."""
    results.append(passed)
    print(f"{'PASS' if passed else 'FAIL'}  {name}{': ' if detail else ''}{detail}")


def close(actual, expected):
    """Compare two numbers that are shown with 2 decimals."""
    return abs(actual - expected) < 0.00501


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def tenure_group(months):
    if months <= 12:
        return "0-12"
    if months <= 24:
        return "13-24"
    if months <= 48:
        return "25-48"
    return "49-72"


def build_from_raw(raw_rows):
    """Apply the cleaning rules again, without Pandas."""
    rows = [{new: raw[old] for new, old in COLUMNS.items()} for raw in raw_rows]
    limits = quantiles([float(row["monthly_charges"]) for row in rows], n=4, method="inclusive")
    names = ["Low", "Medium", "High", "Very high"]
    for row in rows:
        row["tenure"] = int(row["tenure"])
        row["monthly_charges"] = float(row["monthly_charges"])
        row["total_charges"] = float(row["total_charges"].strip() or 0)
        row["senior_citizen"] = "Yes" if row["senior_citizen"] == "1" else "No"
        row["churn_flag"] = int(row["churn"] == "Yes")
        row["tenure_group"] = tenure_group(row["tenure"])
        row["charge_group"] = names[sum(row["monthly_charges"] > limit for limit in limits)]
        row["addon_count"] = sum(row[addon] == "Yes" for addon in ADDONS)
        row["payment_type"] = "Automatic" if "automatic" in row["payment_method"] else "Manual"
    return rows


def count_groups(rows, columns, internet_only=False):
    """Return {group: (customers, churned)}."""
    groups = defaultdict(lambda: [0, 0])
    for row in rows:
        if internet_only and row["internet_service"] == "No":
            continue
        key = tuple(row[column] for column in columns)
        groups[key][0] += 1
        groups[key][1] += row["churn_flag"]
    return {key: tuple(value) for key, value in groups.items()}


def chi_square(groups):
    """Return the chi-square statistic and Cramer's V for {group: (customers, churned)}."""
    total = sum(customers for customers, _ in groups.values())
    churn_rate = sum(left for _, left in groups.values()) / total
    statistic = 0
    for customers, left in groups.values():
        expected_left = customers * churn_rate
        expected_stayed = customers - expected_left
        gap = left - expected_left
        statistic += gap**2 / expected_left + gap**2 / expected_stayed
    return statistic, (statistic / total) ** 0.5


def values(rows, column, churn_flag=None):
    return [row[column] for row in rows if churn_flag is None or row["churn_flag"] == churn_flag]


def main():
    raw = build_from_raw(read_csv(RAW_FILE))
    clean = read_csv(CLEAN_FILE)
    no_blanks = all(value.strip() for row in clean for value in row.values())
    for row in clean:
        row.update({column: float(row[column]) for column in NUMBERS})
        row["tenure"] = int(row["tenure"])
        row["churn_flag"] = int(row["churn_flag"])
        row["addon_count"] = int(row["addon_count"])

    print("--- Clean file against raw file")
    check("rows", len(raw) == len(clean) == 7043, str(len(clean)))
    check("unique customer_id", len(set(values(clean, "customer_id"))) == 7043)
    check("no blank values", no_blanks)
    check("column names", list(clean[0]) == list(raw[0]), f"{len(clean[0])} columns")
    check("every value in every row", raw == clean)

    print("--- Reviewer numbers, calculated from the raw file")
    churned = sum(values(raw, "churn_flag"))
    single_values = [
        ("overall churn rate", churned / len(raw) * 100, 26.54),
        ("monthly charges, all", sum(values(raw, "monthly_charges")), 456116.60),
        ("monthly charges, churned", sum(values(raw, "monthly_charges", 1)), 139130.85),
        ("median tenure, stayed", median(values(raw, "tenure", 0)), 38),
        ("median tenure, churned", median(values(raw, "tenure", 1)), 10),
        ("median monthly charges, stayed", median(values(raw, "monthly_charges", 0)), 64.43),
        ("median monthly charges, churned", median(values(raw, "monthly_charges", 1)), 79.65),
    ]
    for name, actual, expected in single_values:
        check(name, close(actual, expected), f"{actual:.3f} (expected {expected})")
    for (column, group), expected in EXPECTED_RATES.items():
        customers, left = count_groups(raw, [column], column in ADDONS)[(group,)]
        rate = left / customers * 100
        check(f"{column} = {group}", close(rate, expected), f"{rate:.2f}% (expected {expected:.2f}%)")
    combinations = count_groups(raw, ["contract", "tenure_group", "internet_service"])
    customers, left = combinations[("Month-to-month", "0-12", "Fiber optic")]
    rate = left / customers * 100
    passed = customers == 916 and close(rate, 70.20)
    check("Month-to-month + 0-12 + Fiber optic", passed, f"{customers} customers, {rate:.2f}%")

    print("--- Chi-square tests, calculated from the raw file")
    for column, (expected_statistic, expected_v) in EXPECTED_TESTS.items():
        statistic, cramers_v = chi_square(count_groups(raw, [column], column in ADDONS))
        passed = close(statistic, expected_statistic) and round(cramers_v, 3) == expected_v
        check(column, passed, f"chi-square {statistic:.2f}, Cramer's V {cramers_v:.3f}")

    print("--- All analysis tables, raw file against clean file")
    for columns, internet_only in TABLES:
        from_raw = count_groups(raw, columns, internet_only)
        from_clean = count_groups(clean, columns, internet_only)
        name = " x ".join(columns) + (" (internet customers)" if internet_only else "")
        check(name, from_raw == from_clean, f"{len(from_raw)} groups")

    print(f"\n{sum(results)} of {len(results)} checks passed")
    print("PASS: all results match." if all(results) else "FAIL: see the lines above.")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
