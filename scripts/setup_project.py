"""Create .venv, install the packages, and check the data and the results."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENV = ROOT / ".venv"
PYTHON = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def run(python, *arguments):
    """Run Python in the project folder and stop if it fails."""
    subprocess.run([python, *arguments], cwd=ROOT, check=True)


def main():
    if sys.version_info < (3, 12):  # noqa: UP036 (gives older versions a clear message)
        print("FAIL: Python 3.12 or later is needed.")
        return 1
    try:
        if not PYTHON.exists():
            print("Creating .venv...", flush=True)
            run(sys.executable, "-m", "venv", VENV)
        print("Installing packages...", flush=True)
        run(
            PYTHON, "-m", "pip", "install", "--quiet", "--disable-pip-version-check", "-r", "requirements.txt"
        )
        run(PYTHON, "scripts/download_data.py")
        run(PYTHON, "scripts/verify_results.py")
    except subprocess.CalledProcessError:
        print("FAIL: setup stopped. See the message above.")
        return 1
    print("Setup is complete.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
