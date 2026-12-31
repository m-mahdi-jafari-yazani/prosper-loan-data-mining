# Data Selection

This file explains which rows and columns `scripts/build_dataset.py` selects from the raw data. The script does not change any values.

- **Input:** `data/raw/prosperLoanData.csv` (113,937 rows and 81 columns)
- **Output:** `data/interim/selected_loans.csv` (10,074 rows and 27 columns)

## Rows

The rules are applied in this order:

| Rule | Reason | Rows left |
| ---- | ------ | --------: |
| Keep loans with a `ProsperRating` | Older loans use a different rating system and have many unknown values | 84,853 |
| Keep loans that are `Completed`, `Chargedoff`, or `Defaulted` | The result of the other loans is not known yet | 26,005 |
| Keep loans whose full term ended by 2014-03-11 | Newer loans are only finished if they were repaid or defaulted early, so they do not represent all loans | 10,074 |

## Columns

The script keeps 27 columns and drops 54. The numbers in the table are based on the 10,074 selected loans.

| Column | Decision | Reason |
| ------ | -------- | ------ |
| `ListingKey` | Drop | Identifier with no information about the loan |
| `ListingNumber` | Drop | Identifier with no information about the loan |
| `ListingCreationDate` | Keep | Shows when the borrower applied, which is the reference date for the credit history |
| `CreditGrade` | Drop | Empty for all selected loans, because it belongs to the old rating system |
| `Term` | Keep | Main feature of the loan |
| `LoanStatus` | Keep | Shows whether the loan was repaid |
| `ClosedDate` | Drop | Only known after the loan ends |
| `BorrowerAPR` | Drop | Almost the same as `BorrowerRate` (correlation 0.98) |
| `BorrowerRate` | Keep | Main feature of the loan |
| `LenderYield` | Drop | Same information as `BorrowerRate` (correlation 1.00) |
| `EstimatedEffectiveYield` | Drop | Calculated by Prosper from the borrower rate |
| `EstimatedLoss` | Drop | Prosper estimate that follows `BorrowerRate` closely (correlation 0.85) |
| `EstimatedReturn` | Drop | Calculated from the two estimates above |
| `ProsperRating (numeric)` | Keep | Summarizes the risk of the loan |
| `ProsperRating (Alpha)` | Drop | Same as `ProsperRating (numeric)`, but written as letters |
| `ProsperScore` | Keep | Risk score based on Prosper's own history |
| `ListingCategory (numeric)` | Keep | Shows why the borrower needs the money |
| `BorrowerState` | Drop | Has 48 different values, so many groups are small |
| `Occupation` | Drop | Has 67 different values, and 24% of them are only `Other` |
| `EmploymentStatus` | Keep | Shows the employment situation of the borrower |
| `EmploymentStatusDuration` | Keep | Shows how stable the employment is |
| `IsBorrowerHomeowner` | Keep | Shows part of the borrower's financial situation |
| `CurrentlyInGroup` | Drop | Almost constant: 91.8% have the same value |
| `GroupKey` | Drop | Identifier that is empty for 91.9% of the loans |
| `DateCreditPulled` | Drop | Date of an administrative step, not a feature of the borrower |
| `CreditScoreRangeLower` | Keep | Main measure of the borrower's credit quality |
| `CreditScoreRangeUpper` | Drop | Same information as `CreditScoreRangeLower` (correlation 1.00) |
| `FirstRecordedCreditLine` | Keep | Shows how long the borrower has used credit |
| `CurrentCreditLines` | Drop | Almost the same as `OpenCreditLines` (correlation 0.96) |
| `OpenCreditLines` | Keep | Shows how much credit the borrower is using now |
| `TotalCreditLinespast7years` | Drop | Almost the same as `TotalTrades` (correlation 0.94) |
| `OpenRevolvingAccounts` | Drop | Very close to `OpenCreditLines` (correlation 0.89) |
| `OpenRevolvingMonthlyPayment` | Drop | Close to `RevolvingCreditBalance` (correlation 0.75) |
| `InquiriesLast6Months` | Keep | Shows how often the borrower recently asked for credit |
| `TotalInquiries` | Drop | Similar to `InquiriesLast6Months`, which is more recent |
| `CurrentDelinquencies` | Keep | Shows current payment problems |
| `AmountDelinquent` | Drop | Similar to `CurrentDelinquencies`, and 88.6% of the values are zero |
| `DelinquenciesLast7Years` | Keep | Shows past payment problems |
| `PublicRecordsLast10Years` | Keep | Shows serious past problems, such as bankruptcy |
| `PublicRecordsLast12Months` | Drop | Almost constant: 99.0% have the same value |
| `RevolvingCreditBalance` | Keep | Shows the size of the borrower's revolving debt |
| `BankcardUtilization` | Keep | Shows how close the borrower is to the card limits |
| `AvailableBankcardCredit` | Keep | Shows how much card credit is still available |
| `TotalTrades` | Keep | Shows the borrower's overall experience with credit |
| `TradesNeverDelinquent (percentage)` | Drop | Similar to `DelinquenciesLast7Years`, which also shows past payment problems |
| `TradesOpenedLast6Months` | Keep | Shows whether the borrower recently opened new accounts |
| `DebtToIncomeRatio` | Keep | Shows how much of the income is already used for debt |
| `IncomeRange` | Drop | Less detailed version of `StatedMonthlyIncome` |
| `IncomeVerifiable` | Keep | Shows whether the stated income can be proven |
| `StatedMonthlyIncome` | Keep | Shows the borrower's ability to repay |
| `LoanKey` | Drop | Identifier with no information about the loan |
| `TotalProsperLoans` | Keep | Shows whether the borrower has used Prosper before |
| `TotalProsperPaymentsBilled` | Drop | Empty for 66% of the loans, because these borrowers had no earlier loan |
| `OnTimeProsperPayments` | Drop | Empty for 66% of the loans, because these borrowers had no earlier loan |
| `ProsperPaymentsLessThanOneMonthLate` | Drop | Empty for 66% of the loans, because these borrowers had no earlier loan |
| `ProsperPaymentsOneMonthPlusLate` | Drop | Empty for 66% of the loans, because these borrowers had no earlier loan |
| `ProsperPrincipalBorrowed` | Drop | Empty for 66% of the loans, because these borrowers had no earlier loan |
| `ProsperPrincipalOutstanding` | Drop | Empty for 66% of the loans, because these borrowers had no earlier loan |
| `ScorexChangeAtTimeOfListing` | Drop | Empty for 66% of the loans; most of these borrowers had no earlier loan |
| `LoanCurrentDaysDelinquent` | Drop | Only known after the loan is issued |
| `LoanFirstDefaultedCycleNumber` | Drop | Only known after a default, so it reveals the result |
| `LoanMonthsSinceOrigination` | Drop | Depends on when the data was collected, not on the loan |
| `LoanNumber` | Drop | Identifier with no information about the loan |
| `LoanOriginalAmount` | Keep | Main feature of the loan |
| `LoanOriginationDate` | Drop | Only needed to select the rows |
| `LoanOriginationQuarter` | Drop | Less detailed version of `LoanOriginationDate` |
| `MemberKey` | Drop | Identifier with no information about the borrower |
| `MonthlyLoanPayment` | Drop | Can be calculated from the amount, term, and rate |
| `LP_CustomerPayments` | Drop | Only known after the borrower starts paying |
| `LP_CustomerPrincipalPayments` | Drop | Only known after the borrower starts paying |
| `LP_InterestandFees` | Drop | Only known after the borrower starts paying |
| `LP_ServiceFees` | Drop | Only known after the borrower starts paying |
| `LP_CollectionFees` | Drop | Only known after the borrower misses payments |
| `LP_GrossPrincipalLoss` | Drop | Only known after a default, so it reveals the result |
| `LP_NetPrincipalLoss` | Drop | Only known after a default, so it reveals the result |
| `LP_NonPrincipalRecoverypayments` | Drop | Only known after a default, so it reveals the result |
| `PercentFunded` | Drop | Almost constant: 99.9% have the same value |
| `Recommendations` | Drop | Almost constant: 95.3% have the same value |
| `InvestmentFromFriendsCount` | Drop | Almost constant: 96.6% have the same value |
| `InvestmentFromFriendsAmount` | Drop | Almost constant: 96.6% have the same value |
| `Investors` | Drop | Only known after the loan is funded |
