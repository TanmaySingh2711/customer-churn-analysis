"""Download the IBM Telco churn dataset and check that it is the expected file."""

import csv
import hashlib
import sys
import urllib.request
from http.client import HTTPException
from pathlib import Path

URL = (
    "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
)
RAW_FILE = Path(__file__).resolve().parents[1] / "data" / "Telco-Customer-Churn.csv"
EXPECTED = {
    "size in bytes": 970457,
    "sha256": "16320c9c1ec72448db59aa0a26a0b95401046bef5d02fd3aeb906448e3055e91",
    "rows": 7043,
    "columns": 21,
    "unique customerID": 7043,
    "Churn = Yes": 1869,
    "blank TotalCharges": 11,
    "tenure 0": 11,
}


def measure(data):
    """Return the actual value for every expected check."""
    # A damaged file must give FAIL lines and not a crash
    reader = csv.DictReader(data.decode("utf-8", errors="replace").splitlines())
    rows = list(reader)
    return {
        "size in bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "rows": len(rows),
        "columns": len(reader.fieldnames or []),
        "unique customerID": len({row.get("customerID") for row in rows}),
        "Churn = Yes": sum(row.get("Churn") == "Yes" for row in rows),
        "blank TotalCharges": sum(not (row.get("TotalCharges") or "").strip() for row in rows),
        "tenure 0": sum(row.get("tenure") == "0" for row in rows),
    }


def is_correct(data):
    """Print every check and return True if all of them pass."""
    actual = measure(data)
    for name, expected in EXPECTED.items():
        status = "PASS" if actual[name] == expected else "FAIL"
        print(f"{status}  {name}: {actual[name]} (expected {expected})")
    return actual == EXPECTED


def main():
    already_there = RAW_FILE.exists()
    if already_there:
        print("File already exists, no download needed.")
        data = RAW_FILE.read_bytes()
    else:
        print("Downloading the dataset...")
        try:
            with urllib.request.urlopen(URL, timeout=60) as response:
                data = response.read()
        except (OSError, HTTPException) as error:
            print(f"FAIL: the download did not work: {error}")
            return 1

    if not is_correct(data):
        print("FAIL: this is not the expected file. Nothing was saved or changed.")
        return 1

    # Save only a file that passed every check
    if not already_there:
        RAW_FILE.parent.mkdir(parents=True, exist_ok=True)
        RAW_FILE.write_bytes(data)
    print("PASS: the dataset is correct.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
