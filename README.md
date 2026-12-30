# Prosper Loan Data Mining

A data mining course project on the [Prosper Loan Data](https://www.kaggle.com/datasets/henryokam/prosper-loan-data) dataset.

## Setup

Requires Python 3.12. Run this command from the project root:

```bash
python3.12 run.py
```

On Windows, use `py -3.12 run.py`.

It creates the virtual environment, installs the dependencies, downloads the raw dataset to `data/raw/`, and saves the selected loans to `data/interim/`.

Then run `notebooks/02_preparation.ipynb` once to create the final dataset in `data/processed/`. The modeling notebooks need these files.

## Notebooks

| Notebook | Purpose |
| -------- | ------- |
| `01_eda.ipynb` | Explore the selected loans |
| `02_preparation.ipynb` | Prepare and split the final dataset |

## Authors

- Mohammadmahdi Jafari Yazani
- Helia Sadeghi
