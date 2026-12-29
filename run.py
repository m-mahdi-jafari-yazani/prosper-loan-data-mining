"""Run the project setup steps in order."""

import subprocess
import sys

from scripts.setup_environment import ROOT, VENV_PYTHON, setup_environment

SCRIPTS = ["download_data.py", "build_dataset.py"]


def main():
    setup_environment()

    for script in SCRIPTS:
        result = subprocess.run([VENV_PYTHON, ROOT / "scripts" / script])
        if result.returncode != 0:
            sys.exit(f"Error: {script} failed.")

    print("Project is ready.")


if __name__ == "__main__":
    main()
