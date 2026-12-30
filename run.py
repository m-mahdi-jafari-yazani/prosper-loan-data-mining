"""Run all project steps in order."""

import subprocess
import sys

from scripts.setup_environment import ROOT, VENV_PYTHON, setup_environment

SCRIPTS = ["download_data.py", "build_dataset.py", "run_notebooks.py"]


def main():
    setup_environment()

    for script in SCRIPTS:
        result = subprocess.run(
            [VENV_PYTHON, ROOT / "scripts" / script],
            stderr=subprocess.PIPE,
            text=True,
        )
        if result.returncode != 0:
            sys.exit(result.stderr)

    print("\nProject is ready.")


if __name__ == "__main__":
    main()
