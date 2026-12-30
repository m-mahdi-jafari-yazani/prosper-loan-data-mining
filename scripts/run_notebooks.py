"""Run all notebooks in order to create the files they save.

The notebooks themselves are not changed.
"""

import subprocess
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

NOTEBOOK_DIR = Path(__file__).resolve().parents[1] / "notebooks"


def run_notebook(path):
    notebook = nbformat.read(path, as_version=4)
    client = NotebookClient(
        notebook,
        kernel_name="python3",
        timeout=None,
        resources={"metadata": {"path": str(NOTEBOOK_DIR)}},
    )
    client.execute(stderr=subprocess.DEVNULL)


def main():
    for path in sorted(NOTEBOOK_DIR.glob("*.ipynb")):
        print(f"Running {path.name}...", flush=True)
        try:
            run_notebook(path)
        except CellExecutionError as error:
            raise SystemExit(
                f"  Error: {error.ename} {error.evalue}\n"
                "  Open the notebook and run it to see the details."
            )
        print("  Done.")


if __name__ == "__main__":
    main()
