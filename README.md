# Prosper Loan Data Mining

A data mining course project on the [Prosper Loan Data](https://www.kaggle.com/datasets/henryokam/prosper-loan-data) dataset.

## Setup

Requires Python 3.12. Run this command from the project root:

```bash
python3.12 run.py
```

On Windows, use `py -3.12 run.py`.

It creates the virtual environment, installs the dependencies, downloads the raw dataset, selects the loans, and runs all notebooks in order. The data files are saved in `data/`.

## Notebooks

| Notebook | Purpose |
| -------- | ------- |
| `01_data_understanding_and_eda.ipynb` | Explore the selected loans |
| `02_data_preparation.ipynb` | Prepare and split the final dataset |
| `03_association_rules.ipynb` | Find features that often appear together |
| `04_classification.ipynb` | Predict whether a loan will default |
| `05_regression.ipynb` | Predict a numeric value |
| `06_clustering.ipynb` | Group similar loans |

Notebooks 3 to 6 do not depend on each other.

## Authors

- Mohammadmahdi Jafari Yazani
- Helia Sadeghi
