"""Create the virtual environment and install the dependencies."""

import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENV_DIR = ROOT / ".venv"
if sys.platform == "win32":
    VENV_PYTHON = VENV_DIR / "Scripts" / "python.exe"
else:
    VENV_PYTHON = VENV_DIR / "bin" / "python"


def setup_environment():
    if sys.version_info[:2] != (3, 12):
        sys.exit("Error: Python 3.12 is required.")

    print("Creating virtual environment...", flush=True)
    if VENV_PYTHON.exists():
        print("  Already exists.")
    else:
        venv.create(VENV_DIR, with_pip=True)
        print("  Done.")

    print("Installing dependencies...", flush=True)
    result = subprocess.run(
        [
            VENV_PYTHON, "-m", "pip", "install",
            "--disable-pip-version-check", "-r", ROOT / "requirements.txt",
        ],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        sys.exit(f"  Error: could not install the dependencies.\n{result.stderr}")
    if "Successfully installed" in result.stdout:
        print("  Done.")
    else:
        print("  Already installed.")


if __name__ == "__main__":
    setup_environment()
