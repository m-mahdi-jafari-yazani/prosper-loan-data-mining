"""Build the final dataset from the raw Prosper loan data."""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
RAW_FILE = DATA_DIR / "raw" / "prosperLoanData.csv"
OUTPUT_FILE = DATA_DIR / "processed" / "prosper_loans.csv"

FINISHED_STATUSES = ["Completed", "Chargedoff", "Defaulted"]
CUTOFF_DATE = pd.Timestamp("2014-03-11")
EXPECTED_SHAPE = (10074, 26)

LISTING_CATEGORIES = {
    0: "Not Available",
    1: "Debt Consolidation",
    2: "Home Improvement",
    3: "Business",
    4: "Personal Loan",
    5: "Student Use",
    6: "Auto",
    7: "Other",
    8: "Baby & Adoption",
    9: "Boat",
    10: "Cosmetic Procedure",
    11: "Engagement Ring",
    12: "Green Loans",
    13: "Household Expenses",
    14: "Large Purchases",
    15: "Medical/Dental",
    16: "Motorcycle",
    17: "RV",
    18: "Taxes",
    19: "Vacation",
    20: "Wedding Loans",
}

FINAL_COLUMNS = [
    "Term",
    "LoanOriginalAmount",
    "ListingCategory",
    "ProsperRating",
    "ProsperScore",
    "EmploymentStatus",
    "EmploymentStatusDuration",
    "IsBorrowerHomeowner",
    "IncomeVerifiable",
    "StatedMonthlyIncome",
    "DebtToIncomeRatio",
    "CreditScoreRangeLower",
    "CreditHistoryYears",
    "OpenCreditLines",
    "TotalTrades",
    "TradesOpenedLast6Months",
    "InquiriesLast6Months",
    "CurrentDelinquencies",
    "DelinquenciesLast7Years",
    "PublicRecordsLast10Years",
    "RevolvingCreditBalance",
    "BankcardUtilization",
    "AvailableBankcardCredit",
    "TotalProsperLoans",
    "BorrowerRate",
    "IsDefault",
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


def select_columns(df):
    df = df.rename(columns={
        "ProsperRating (numeric)": "ProsperRating",
        "ListingCategory (numeric)": "ListingCategory",
    })

    listing_dates = pd.to_datetime(df["ListingCreationDate"], format="mixed")
    first_credit_dates = pd.to_datetime(
        df["FirstRecordedCreditLine"], format="mixed"
    )
    credit_history_days = (listing_dates - first_credit_dates).dt.days

    df = df.assign(
        ListingCategory=df["ListingCategory"].map(LISTING_CATEGORIES),
        CreditHistoryYears=(credit_history_days / 365.25).round(2),
        TotalProsperLoans=df["TotalProsperLoans"].fillna(0),
        IsDefault=(df["LoanStatus"] != "Completed").astype(int),
    )
    return df[FINAL_COLUMNS]


def main():
    raw = pd.read_csv(RAW_FILE, low_memory=False)
    selected = select_rows(raw)
    if selected["ListingKey"].duplicated().any():
        raise SystemExit("Error: the selected loans contain duplicates.")

    dataset = select_columns(selected)
    if dataset.shape != EXPECTED_SHAPE:
        raise SystemExit(f"Error: unexpected dataset shape {dataset.shape}.")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    dataset.to_csv(OUTPUT_FILE, index=False)
    print(f"Final dataset {dataset.shape} saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
