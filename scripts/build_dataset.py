"""Select the rows and columns used in the project from the raw data."""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
RAW_FILE = DATA_DIR / "raw" / "prosperLoanData.csv"
OUTPUT_FILE = DATA_DIR / "interim" / "selected_loans.csv"

FINISHED_STATUSES = ["Completed", "Chargedoff", "Defaulted"]
CUTOFF_DATE = pd.Timestamp("2014-03-11")
EXPECTED_SHAPE = (10074, 27)

COLUMNS = [
    "ListingCreationDate",
    "Term",
    "LoanStatus",
    "BorrowerRate",
    "ProsperRating (numeric)",
    "ProsperScore",
    "ListingCategory (numeric)",
    "EmploymentStatus",
    "EmploymentStatusDuration",
    "IsBorrowerHomeowner",
    "CreditScoreRangeLower",
    "FirstRecordedCreditLine",
    "OpenCreditLines",
    "InquiriesLast6Months",
    "CurrentDelinquencies",
    "DelinquenciesLast7Years",
    "PublicRecordsLast10Years",
    "RevolvingCreditBalance",
    "BankcardUtilization",
    "AvailableBankcardCredit",
    "TotalTrades",
    "TradesOpenedLast6Months",
    "DebtToIncomeRatio",
    "IncomeVerifiable",
    "StatedMonthlyIncome",
    "TotalProsperLoans",
    "LoanOriginalAmount",
]


def select_rows(df):
    print(f"Raw rows: {len(df)}")

    df = df[df["ProsperRating (numeric)"].notna()]
    print(f"After keeping the new period: {len(df)}")

    df = df[df["LoanStatus"].isin(FINISHED_STATUSES)]
    print(f"After keeping finished loans: {len(df)}")

    start_dates = pd.to_datetime(df["LoanOriginationDate"], format="mixed")
    end_dates = pd.Series(
        [
            start + pd.DateOffset(months=term)
            for start, term in zip(start_dates, df["Term"])
        ],
        index=df.index,
    )
    df = df[end_dates <= CUTOFF_DATE]
    print(f"After keeping loans with a full term: {len(df)}")
    return df


def main():
    raw = pd.read_csv(RAW_FILE, low_memory=False)
    selected = select_rows(raw)
    if selected["ListingKey"].duplicated().any():
        raise SystemExit("Error: the selected loans contain duplicates.")

    selected = selected[COLUMNS]
    if selected.shape != EXPECTED_SHAPE:
        raise SystemExit(f"Error: unexpected dataset shape {selected.shape}.")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    selected.to_csv(OUTPUT_FILE, index=False)
    print(f"Selected data {selected.shape} saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
