"""Download the Prosper loan dataset into data/raw/ and verify its hash."""

import contextlib
import hashlib
import io
import shutil
from pathlib import Path

import kagglehub

DATASET = "henryokam/prosper-loan-data/versions/1"
DATASET_URL = "https://www.kaggle.com/datasets/henryokam/prosper-loan-data"
FILE_NAME = "prosperLoanData.csv"
SHA256 = "71c1c1931f65bc4d2e3a8f3603d865e074e327b2271590f3a06829197b9cce0f"
DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "raw" / FILE_NAME


def is_valid(path):
    if not path.exists():
        return False
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest() == SHA256


def download(force):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            folder = kagglehub.dataset_download(DATASET, force_download=force)
    except OSError as error:
        raise SystemExit(
            f"  Error: could not download the dataset.\n{error}\n\n"
            "Check your network connection and run the script again, or "
            f"download the dataset from\n{DATASET_URL}\n"
            f"and place the CSV file at\n{DATA_FILE}"
        )
    return Path(folder) / FILE_NAME


def main():
    print("Downloading dataset...", flush=True)
    if is_valid(DATA_FILE):
        print("  Already downloaded.")
        return
    is_corrupted = DATA_FILE.exists()

    source = download(force=False)
    if not is_valid(source):
        source = download(force=True)
    if not is_valid(source):
        raise SystemExit("  Error: the downloaded file has an unexpected hash.")

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, DATA_FILE)
    if is_corrupted:
        print("  The old file was corrupted and has been replaced.")
    else:
        print("  Done.")


if __name__ == "__main__":
    main()
