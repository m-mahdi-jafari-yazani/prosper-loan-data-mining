# Processed Data

This file describes the final dataset used in the analysis. It is built by `notebooks/02_data_preparation.ipynb`.

- **File:** `data/processed/prosper_loans.csv`
- **Size:** 10,074 rows and 26 columns
- **Unit of observation:** one finished loan on Prosper

## Columns

| Column | Description | Missing (%) |
| ------ | ----------- | ----------: |
| `Term` | Loan length in months (12 or 36) | 0.00 |
| `BorrowerRate` | Interest rate paid by the borrower, excluding fees | 0.00 |
| `ProsperRating` | Prosper risk rating, from 1 (highest risk) to 7 (lowest risk) | 0.00 |
| `ProsperScore` | Prosper custom risk score, from 1 (highest risk) to 10 (lowest risk) | 0.00 |
| `ListingCategory` | Loan purpose chosen by the borrower | 0.00 |
| `EmploymentStatus` | Employment status of the borrower | 0.00 |
| `EmploymentStatusDuration` | Time in the current employment status, in months | 0.07 |
| `IsBorrowerHomeowner` | Whether the borrower has a mortgage or provided proof of owning a home | 0.00 |
| `CreditScoreRangeLower` | Lower bound of the borrower's credit score range | 0.00 |
| `OpenCreditLines` | Number of open credit lines | 0.00 |
| `InquiriesLast6Months` | Number of credit inquiries in the past 6 months | 0.00 |
| `CurrentDelinquencies` | Number of accounts currently delinquent | 0.00 |
| `DelinquenciesLast7Years` | Number of delinquencies in the past 7 years | 0.00 |
| `PublicRecordsLast10Years` | Number of public records, such as bankruptcies, in the past 10 years | 0.00 |
| `RevolvingCreditBalance` | Total revolving credit balance, in USD | 0.00 |
| `BankcardUtilization` | Share of available revolving credit in use | 0.00 |
| `AvailableBankcardCredit` | Total available bank card credit, in USD | 0.00 |
| `TotalTrades` | Number of credit accounts ever opened | 0.00 |
| `TradesOpenedLast6Months` | Number of credit accounts opened in the past 6 months | 0.00 |
| `DebtToIncomeRatio` | Borrower's debt-to-income ratio, capped at 10.01 | 11.24 |
| `IncomeVerifiable` | Whether the borrower said they can provide proof of income | 0.00 |
| `StatedMonthlyIncome` | Monthly income stated by the borrower, in USD | 0.00 |
| `TotalProsperLoans` | Number of earlier Prosper loans | 0.00 |
| `LoanOriginalAmount` | Original loan amount, in USD | 0.00 |
| `IsDefault` | 1 if the loan was charged off or defaulted, 0 if it was repaid | 0.00 |
| `CreditHistoryYears` | Years between the first credit line and the listing | 0.00 |

## Key Points

- All loans are finished and their full term has passed. Of these, 84.8% were repaid and 15.2% were not.
- `IsDefault` was built from `LoanStatus`, and `CreditHistoryYears` was built from `ListingCreationDate` and `FirstRecordedCreditLine`.
- `ListingCategory` and `ProsperRating` have shorter names than in the raw data, and the codes in `ListingCategory` were replaced with names.
- Missing values in `TotalProsperLoans` were replaced with 0, because they mean that the borrower had no earlier loans.
- The same loans are also saved in two parts: `train.csv` (8,059 loans) and `test.csv` (2,015 loans).
