"""Download the Prosper loan dataset into data/raw/ and verify its hash."""

import hashlib
import shutil
from pathlib import Path

import kagglehub

DATASET = "henryokam/prosper-loan-data/versions/1"
FILE_NAME = "prosperLoanData.csv"
SHA256 = "71c1c1931f65bc4d2e3a8f3603d865e074e327b2271590f3a06829197b9cce0f"
DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "raw" / FILE_NAME


def is_valid(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest() == SHA256


def main():
    if DATA_FILE.exists():
        if is_valid(DATA_FILE):
            print("Dataset is ready.")
            return
        print("Dataset is corrupted, downloading again.")
        DATA_FILE.unlink()

    cache_dir = Path(kagglehub.dataset_download(DATASET, force_download=True))
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(cache_dir / FILE_NAME, DATA_FILE)

    if not is_valid(DATA_FILE):
        DATA_FILE.unlink()
        raise SystemExit("Error: the downloaded file has an unexpected hash.")
    print(f"Dataset saved to {DATA_FILE}")


if __name__ == "__main__":
    main()