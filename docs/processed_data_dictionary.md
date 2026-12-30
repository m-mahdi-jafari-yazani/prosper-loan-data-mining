# Processed Data Dictionary

This file describes the final dataset used in the analysis. It is built by `notebooks/02_data_preparation.ipynb` from the loans selected in `data_selection.md`.

- **File:** `data/processed/prosper_loans.csv`
- **Size:** 10,074 rows and 26 columns
- **Unit of observation:** one finished Prosper loan
- **Classification target:** `IsDefault`
- **Split:** `train.csv` (8,059 loans) and `test.csv` (2,015 loans) have the same columns and the same default rate

## Columns

| Column | Description | Type | Missing (%) |
| ------ | ----------- | ---- | ----------: |
| `Term` | Loan length in months (12 or 36) | Numeric | 0.00 |
| `BorrowerRate` | Interest rate paid by the borrower, excluding fees | Numeric | 0.00 |
| `ProsperRating` | Prosper risk rating, from 1 (highest risk) to 7 (lowest risk) | Ordinal | 0.00 |
| `ProsperScore` | Prosper custom risk score, from 1 (highest risk) to 10 (lowest risk) | Ordinal | 0.00 |
| `ListingCategory` | Loan purpose chosen by the borrower | Categorical | 0.00 |
| `EmploymentStatus` | Employment status of the borrower | Categorical | 0.00 |
| `EmploymentStatusDuration` | Time in the current employment status, in months | Numeric | 0.07 |
| `IsBorrowerHomeowner` | Whether the borrower has a mortgage or provided proof of owning a home | Boolean | 0.00 |
| `CreditScoreRangeLower` | Lower bound of the borrower's credit score range | Numeric | 0.00 |
| `OpenCreditLines` | Number of open credit lines | Numeric | 0.00 |
| `InquiriesLast6Months` | Number of credit inquiries in the past 6 months | Numeric | 0.00 |
| `CurrentDelinquencies` | Number of accounts currently delinquent | Numeric | 0.00 |
| `DelinquenciesLast7Years` | Number of delinquencies in the past 7 years | Numeric | 0.00 |
| `PublicRecordsLast10Years` | Number of public records, such as bankruptcies, in the past 10 years | Numeric | 0.00 |
| `RevolvingCreditBalance` | Total revolving credit balance, in USD | Numeric | 0.00 |
| `BankcardUtilization` | Share of available revolving credit in use | Numeric | 0.00 |
| `AvailableBankcardCredit` | Total available bank card credit, in USD | Numeric | 0.00 |
| `TotalTrades` | Number of credit accounts ever opened | Numeric | 0.00 |
| `TradesOpenedLast6Months` | Number of credit accounts opened in the past 6 months | Numeric | 0.00 |
| `DebtToIncomeRatio` | Borrower's debt-to-income ratio, capped at 10.01 | Numeric | 11.24 |
| `IncomeVerifiable` | Whether the borrower said they can provide proof of income | Boolean | 0.00 |
| `StatedMonthlyIncome` | Monthly income stated by the borrower, in USD | Numeric | 0.00 |
| `TotalProsperLoans` | Number of earlier Prosper loans | Numeric | 0.00 |
| `LoanOriginalAmount` | Original loan amount, in USD | Numeric | 0.00 |
| `IsDefault` | 1 if the loan was charged off or defaulted, 0 if it was repaid | Binary | 0.00 |
| `CreditHistoryYears` | Years between the first credit line and the listing | Numeric | 0.00 |

## Changes From the Selected Data

| Column | Change |
| ------ | ------ |
| `IsDefault` | Built from `LoanStatus`: `Completed` is 0, `Chargedoff` and `Defaulted` are 1 |
| `CreditHistoryYears` | Built from `ListingCreationDate` and `FirstRecordedCreditLine` |
| `ListingCategory` | Renamed from `ListingCategory (numeric)`; codes are replaced with names |
| `ProsperRating` | Renamed from `ProsperRating (numeric)` |
| `TotalProsperLoans` | Missing values are replaced with 0, because they mean no earlier loans |

## Notes

- `DebtToIncomeRatio` is missing for 1,132 loans, and 1,129 of them have unverifiable income. These values are not missing at random.
- Missing values and outliers are not changed here. They are handled in the notebook of each method.
