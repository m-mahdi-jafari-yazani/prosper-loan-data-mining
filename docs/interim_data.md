# Interim Data

This file describes the loans selected from the raw data. The file is built by `scripts/build_dataset.py`, and the selection rules are explained in `data_selection.md`.

- **File:** `data/interim/selected_loans.csv`
- **Size:** 10,074 rows and 27 columns
- **Unit of observation:** one finished loan on Prosper

## Columns

| Column | Description | Missing (%) |
| ------ | ----------- | ----------: |
| `ListingCreationDate` | Date and time the listing was created | 0.00 |
| `Term` | Loan length in months (12 or 36) | 0.00 |
| `LoanStatus` | Final result of the loan: completed, charged off, or defaulted | 0.00 |
| `BorrowerRate` | Interest rate paid by the borrower, excluding fees | 0.00 |
| `ProsperRating (numeric)` | Prosper risk rating as a number, from 1 (HR, highest risk) to 7 (AA, lowest risk) | 0.00 |
| `ProsperScore` | Prosper custom risk score, from 1 (highest risk) to 10 (lowest risk) | 0.00 |
| `ListingCategory (numeric)` | Loan purpose chosen by the borrower, as a code from 0 to 20; 0 means not available | 0.00 |
| `EmploymentStatus` | Employment status of the borrower | 0.00 |
| `EmploymentStatusDuration` | Time in the current employment status, in months | 0.07 |
| `IsBorrowerHomeowner` | Whether the borrower has a mortgage or provided proof of owning a home | 0.00 |
| `CreditScoreRangeLower` | Lower bound of the borrower's credit score range | 0.00 |
| `FirstRecordedCreditLine` | Date the borrower's first credit line was opened | 0.00 |
| `OpenCreditLines` | Number of open credit lines | 0.00 |
| `InquiriesLast6Months` | Number of credit inquiries in the past 6 months | 0.00 |
| `CurrentDelinquencies` | Number of accounts currently delinquent | 0.00 |
| `DelinquenciesLast7Years` | Number of delinquencies in the past 7 years | 0.00 |
| `PublicRecordsLast10Years` | Number of public records, such as bankruptcies, in the past 10 years | 0.00 |
| `RevolvingCreditBalance` | Total revolving credit balance, in USD | 0.00 |
| `BankcardUtilization` | Share of available revolving credit in use | 0.00 |
| `AvailableBankcardCredit` | Total available bank card credit, in USD | 0.00 |
| `TotalTrades` | Number of credit accounts (trade lines) ever opened | 0.00 |
| `TradesOpenedLast6Months` | Number of credit accounts opened in the past 6 months | 0.00 |
| `DebtToIncomeRatio` | Borrower's debt-to-income ratio, capped at 10.01; empty if not available | 11.24 |
| `IncomeVerifiable` | Whether the borrower said they can provide proof of income | 0.00 |
| `StatedMonthlyIncome` | Monthly income stated by the borrower, in USD | 0.00 |
| `TotalProsperLoans` | Number of earlier Prosper loans; empty if none | 66.02 |
| `LoanOriginalAmount` | Original loan amount, in USD | 0.00 |

## Key Points

- All loans are finished and their full term has passed.
- All loans belong to the newer rating system, and their listings were created between July 2009 and March 2013.
- Loan terms are 12 or 36 months. No 60-month loan is included.
- The column names and values are the same as in the raw data.
