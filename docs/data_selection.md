# Data Selection

This file explains which rows and columns were selected from the raw data and why. The rules are applied by `scripts/build_dataset.py`, which does not change any values. Column meanings are in `raw_data_dictionary.md`.

**Result:** 10,074 loans and 27 columns, saved to `data/interim/selected_loans.csv`.

## Row Selection

| Step | Rule | Rows left |
| ---: | ---- | --------: |
| 0 | Raw data | 113,937 |
| 1 | Keep loans that have a `ProsperRating` | 84,853 |
| 2 | Keep loans with status `Completed`, `Chargedoff`, or `Defaulted` | 26,005 |
| 3 | Keep loans whose full term ended by 2014-03-11 (`LoanOriginationDate` + `Term`) | 10,074 |

**Why step 1?** Prosper changed its rating system in July 2009. Older loans use a different rating, and many of their values are missing. For example, the loan purpose is unknown for 58.3% of finished older loans, and about 26% have no `BankcardUtilization`.

**Why step 2?** The final result of open loans is unknown, so they cannot be labeled as default or non-default.

**Why step 3?** The data ends in March 2014. Among recent loans, those that defaulted or were repaid early are already finished, while most healthy loans are still open. Keeping every finished loan would therefore overstate the default rate. For loans issued in 2012, the default rate is 32.2% among finished loans, but only 13.4% of all loans had defaulted by then. Keeping only loans whose full term has passed avoids most of this bias.

**Duplicates:** the raw data has 871 repeated listing keys. None of them remain after the three steps, so no extra rule is needed.

### Limitations

- The dataset has no 60-month loans, so the results do not apply to them.
- Most loans were issued between July 2009 and March 2011.
- The classes are imbalanced: 1,530 loans (15.2%) defaulted.

## Column Selection

Of the 81 raw columns, 27 are kept and 54 are dropped. A column is dropped if it is:

- **Identifier:** it only names a record.
- **Leakage:** it is only known after the loan is issued.
- **Low variation:** more than 90% of its values are the same.
- **Mostly missing:** more than half of its values are missing.
- **Redundant:** another column gives the same or very similar information.
- **Too many categories:** it has dozens of categories.
- **Date:** it describes time, not the borrower or the loan.

Percentages and correlations are computed on the 10,074 selected loans.

| Column | Decision | Reason |
| ------ | -------- | ------ |
| `ListingKey` | Drop | Identifier |
| `ListingNumber` | Drop | Identifier |
| `ListingCreationDate` | Keep | Needed to compute the length of the credit history |
| `CreditGrade` | Drop | 100% missing in the new period |
| `Term` | Keep | Basic loan feature |
| `LoanStatus` | Keep | Final result of the loan; used to build the default label |
| `ClosedDate` | Drop | Leakage: known only after the loan ends |
| `BorrowerAPR` | Drop | Redundant: correlation of 0.98 with `BorrowerRate` |
| `BorrowerRate` | Keep | Basic loan feature |
| `LenderYield` | Drop | Redundant: correlation of 1.00 with `BorrowerRate` |
| `EstimatedEffectiveYield` | Drop | Redundant: calculated from the borrower rate |
| `EstimatedLoss` | Drop | Redundant: correlation of 0.85 with `BorrowerRate` |
| `EstimatedReturn` | Drop | Redundant: calculated from the two estimates above |
| `ProsperRating (numeric)` | Keep | Overall risk level of the loan |
| `ProsperRating (Alpha)` | Drop | Redundant: same as `ProsperRating (numeric)` |
| `ProsperScore` | Keep | Risk score based on Prosper data |
| `ListingCategory (numeric)` | Keep | Purpose of the loan |
| `BorrowerState` | Drop | Too many categories (48) |
| `Occupation` | Drop | Too many categories (67); 24% are `Other` |
| `EmploymentStatus` | Keep | Employment situation |
| `EmploymentStatusDuration` | Keep | Job stability |
| `IsBorrowerHomeowner` | Keep | Financial situation |
| `CurrentlyInGroup` | Drop | Low variation: 91.8% have the same value |
| `GroupKey` | Drop | Identifier; 91.9% missing |
| `DateCreditPulled` | Drop | Date |
| `CreditScoreRangeLower` | Keep | Main measure of credit quality |
| `CreditScoreRangeUpper` | Drop | Redundant: correlation of 1.00 with `CreditScoreRangeLower` |
| `FirstRecordedCreditLine` | Keep | Needed to compute the length of the credit history |
| `CurrentCreditLines` | Drop | Redundant: correlation of 0.96 with `OpenCreditLines` |
| `OpenCreditLines` | Keep | Number of active credit lines |
| `TotalCreditLinespast7years` | Drop | Redundant: correlation of 0.94 with `TotalTrades` |
| `OpenRevolvingAccounts` | Drop | Redundant: correlation of 0.89 with `OpenCreditLines` |
| `OpenRevolvingMonthlyPayment` | Drop | Redundant: correlation of 0.75 with `RevolvingCreditBalance` |
| `InquiriesLast6Months` | Keep | Recent demand for credit |
| `TotalInquiries` | Drop | Redundant: similar meaning to `InquiriesLast6Months` |
| `CurrentDelinquencies` | Keep | Current payment problems |
| `AmountDelinquent` | Drop | Redundant: similar meaning to `CurrentDelinquencies`; 88.6% are zero |
| `DelinquenciesLast7Years` | Keep | Past payment problems |
| `PublicRecordsLast10Years` | Keep | Serious past problems, such as bankruptcy |
| `PublicRecordsLast12Months` | Drop | Low variation: 99.0% have the same value |
| `RevolvingCreditBalance` | Keep | Amount of revolving debt |
| `BankcardUtilization` | Keep | Debt pressure |
| `AvailableBankcardCredit` | Keep | Remaining credit capacity |
| `TotalTrades` | Keep | Credit experience |
| `TradesNeverDelinquent (percentage)` | Drop | Redundant: similar meaning to `DelinquenciesLast7Years` |
| `TradesOpenedLast6Months` | Keep | Recent credit activity |
| `DebtToIncomeRatio` | Keep | Ability to repay |
| `IncomeRange` | Drop | Redundant: can be built from `StatedMonthlyIncome` |
| `IncomeVerifiable` | Keep | Reliability of the stated income |
| `StatedMonthlyIncome` | Keep | Borrower income |
| `LoanKey` | Drop | Identifier |
| `TotalProsperLoans` | Keep | Earlier experience with Prosper |
| `TotalProsperPaymentsBilled` | Drop | Mostly missing (66%) |
| `OnTimeProsperPayments` | Drop | Mostly missing (66%) |
| `ProsperPaymentsLessThanOneMonthLate` | Drop | Mostly missing (66%) |
| `ProsperPaymentsOneMonthPlusLate` | Drop | Mostly missing (66%) |
| `ProsperPrincipalBorrowed` | Drop | Mostly missing (66%) |
| `ProsperPrincipalOutstanding` | Drop | Mostly missing (66%) |
| `ScorexChangeAtTimeOfListing` | Drop | Mostly missing (66%) |
| `LoanCurrentDaysDelinquent` | Drop | Leakage: known only after the loan is issued |
| `LoanFirstDefaultedCycleNumber` | Drop | Leakage: filled almost only for defaulted loans |
| `LoanMonthsSinceOrigination` | Drop | Depends on the date the data was exported |
| `LoanNumber` | Drop | Identifier |
| `LoanOriginalAmount` | Keep | Basic loan feature |
| `LoanOriginationDate` | Drop | Date; only used to select rows |
| `LoanOriginationQuarter` | Drop | Date |
| `MemberKey` | Drop | Identifier |
| `MonthlyLoanPayment` | Drop | Redundant: calculated from the amount, term, and rate |
| `LP_CustomerPayments` | Drop | Leakage: known only after the loan is issued |
| `LP_CustomerPrincipalPayments` | Drop | Leakage: known only after the loan is issued |
| `LP_InterestandFees` | Drop | Leakage: known only after the loan is issued |
| `LP_ServiceFees` | Drop | Leakage: known only after the loan is issued |
| `LP_CollectionFees` | Drop | Leakage: known only after the loan is issued |
| `LP_GrossPrincipalLoss` | Drop | Leakage: direct result of a default |
| `LP_NetPrincipalLoss` | Drop | Leakage: direct result of a default |
| `LP_NonPrincipalRecoverypayments` | Drop | Leakage: known only after a default |
| `PercentFunded` | Drop | Low variation: 99.9% have the same value |
| `Recommendations` | Drop | Low variation: 95.3% have the same value |
| `InvestmentFromFriendsCount` | Drop | Low variation: 96.6% have the same value |
| `InvestmentFromFriendsAmount` | Drop | Low variation: 96.6% have the same value |
| `Investors` | Drop | Leakage: known only after the loan is funded |
