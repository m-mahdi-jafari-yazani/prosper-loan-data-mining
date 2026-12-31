# Raw Data

This file describes the raw [Prosper Loan Data](https://www.kaggle.com/datasets/henryokam/prosper-loan-data) dataset.

- **File:** `data/raw/prosperLoanData.csv`
- **Size:** 113,937 rows and 81 columns
- **Unit of observation:** one loan listing on Prosper, a US peer-to-peer lending platform

## Columns

| Column | Description | Missing (%) |
| ------ | ----------- | ----------: |
| `ListingKey` | Unique text key of the listing | 0.00 |
| `ListingNumber` | Public number of the listing | 0.00 |
| `ListingCreationDate` | Date and time the listing was created | 0.00 |
| `CreditGrade` | Credit rating used for listings before July 2009 | 74.59 |
| `Term` | Loan length in months | 0.00 |
| `LoanStatus` | Current state of the loan, such as completed, current, or charged off | 0.00 |
| `ClosedDate` | Date the loan was closed; empty for open loans | 51.65 |
| `BorrowerAPR` | Annual percentage rate paid by the borrower, including fees | 0.02 |
| `BorrowerRate` | Interest rate paid by the borrower, excluding fees | 0.00 |
| `LenderYield` | Borrower interest rate minus the servicing fee | 0.00 |
| `EstimatedEffectiveYield` | Borrower rate minus servicing fee and expected uncollected interest, plus expected late fees (after July 2009) | 25.53 |
| `EstimatedLoss` | Expected principal loss from charge-offs (after July 2009) | 25.53 |
| `EstimatedReturn` | Estimated effective yield minus estimated loss (after July 2009) | 25.53 |
| `ProsperRating (numeric)` | Prosper risk rating as a number, from 1 (HR, highest risk) to 7 (AA, lowest risk) (after July 2009) | 25.53 |
| `ProsperRating (Alpha)` | Prosper risk rating as a letter grade, from HR to AA (after July 2009) | 25.53 |
| `ProsperScore` | Prosper custom risk score, officially from 1 to 10; higher means lower risk (after July 2009) | 25.53 |
| `ListingCategory (numeric)` | Loan purpose chosen by the borrower, as a code from 0 to 20; 0 means not available | 0.00 |
| `BorrowerState` | US state of the borrower | 4.84 |
| `Occupation` | Occupation chosen by the borrower | 3.15 |
| `EmploymentStatus` | Employment status of the borrower | 1.98 |
| `EmploymentStatusDuration` | Time in the current employment status, in months | 6.69 |
| `IsBorrowerHomeowner` | Whether the borrower has a mortgage or provided proof of owning a home | 0.00 |
| `CurrentlyInGroup` | Whether the borrower was in a Prosper group when the listing was created | 0.00 |
| `GroupKey` | Unique key of the borrower's Prosper group; empty if none | 88.29 |
| `DateCreditPulled` | Date the credit profile was pulled | 0.00 |
| `CreditScoreRangeLower` | Lower bound of the borrower's credit score range | 0.52 |
| `CreditScoreRangeUpper` | Upper bound of the borrower's credit score range | 0.52 |
| `FirstRecordedCreditLine` | Date the borrower's first credit line was opened | 0.61 |
| `CurrentCreditLines` | Number of current credit lines | 6.67 |
| `OpenCreditLines` | Number of open credit lines | 6.67 |
| `TotalCreditLinespast7years` | Number of credit lines in the past 7 years | 0.61 |
| `OpenRevolvingAccounts` | Number of open revolving accounts, such as credit cards | 0.00 |
| `OpenRevolvingMonthlyPayment` | Monthly payment on revolving accounts, in USD | 0.00 |
| `InquiriesLast6Months` | Number of credit inquiries in the past 6 months | 0.61 |
| `TotalInquiries` | Total number of credit inquiries | 1.02 |
| `CurrentDelinquencies` | Number of accounts currently delinquent | 0.61 |
| `AmountDelinquent` | Amount currently delinquent, in USD | 6.69 |
| `DelinquenciesLast7Years` | Number of delinquencies in the past 7 years | 0.87 |
| `PublicRecordsLast10Years` | Number of public records, such as bankruptcies, in the past 10 years | 0.61 |
| `PublicRecordsLast12Months` | Number of public records in the past 12 months | 6.67 |
| `RevolvingCreditBalance` | Total revolving credit balance, in USD | 6.67 |
| `BankcardUtilization` | Share of available revolving credit in use | 6.67 |
| `AvailableBankcardCredit` | Total available bank card credit, in USD | 6.62 |
| `TotalTrades` | Number of credit accounts (trade lines) ever opened | 6.62 |
| `TradesNeverDelinquent (percentage)` | Share of credit accounts that were never delinquent | 6.62 |
| `TradesOpenedLast6Months` | Number of credit accounts opened in the past 6 months | 6.62 |
| `DebtToIncomeRatio` | Borrower's debt-to-income ratio, capped at 10.01; empty if not available | 7.51 |
| `IncomeRange` | Borrower's yearly income range | 0.00 |
| `IncomeVerifiable` | Whether the borrower said they can provide proof of income | 0.00 |
| `StatedMonthlyIncome` | Monthly income stated by the borrower, in USD | 0.00 |
| `LoanKey` | Unique text key of the loan | 0.00 |
| `TotalProsperLoans` | Number of earlier Prosper loans; empty if none | 80.62 |
| `TotalProsperPaymentsBilled` | Number of payments billed on earlier Prosper loans | 80.62 |
| `OnTimeProsperPayments` | Number of on-time payments on earlier Prosper loans | 80.62 |
| `ProsperPaymentsLessThanOneMonthLate` | Number of payments less than one month late on earlier Prosper loans | 80.62 |
| `ProsperPaymentsOneMonthPlusLate` | Number of payments one month or more late on earlier Prosper loans | 80.62 |
| `ProsperPrincipalBorrowed` | Total principal borrowed on earlier Prosper loans, in USD | 80.62 |
| `ProsperPrincipalOutstanding` | Principal still owed on earlier Prosper loans, in USD | 80.62 |
| `ScorexChangeAtTimeOfListing` | Change in credit score since the last Prosper loan; empty if none | 83.39 |
| `LoanCurrentDaysDelinquent` | Number of days the loan is delinquent | 0.00 |
| `LoanFirstDefaultedCycleNumber` | Billing cycle in which the loan was charged off; empty if it was not | 85.12 |
| `LoanMonthsSinceOrigination` | Number of months since the loan was issued | 0.00 |
| `LoanNumber` | Unique number of the loan | 0.00 |
| `LoanOriginalAmount` | Original loan amount, in USD | 0.00 |
| `LoanOriginationDate` | Date the loan was issued | 0.00 |
| `LoanOriginationQuarter` | Quarter in which the loan was issued | 0.00 |
| `MemberKey` | Unique key of the borrower | 0.00 |
| `MonthlyLoanPayment` | Scheduled monthly payment, in USD | 0.00 |
| `LP_CustomerPayments` | Total payments made by the borrower before any charge-off, in USD | 0.00 |
| `LP_CustomerPrincipalPayments` | Principal paid by the borrower before any charge-off, in USD | 0.00 |
| `LP_InterestandFees` | Interest and fees paid by the borrower before any charge-off, in USD | 0.00 |
| `LP_ServiceFees` | Service fees paid by the investors, in USD | 0.00 |
| `LP_CollectionFees` | Collection fees paid by the investors, in USD | 0.00 |
| `LP_GrossPrincipalLoss` | Principal lost to charge-off, before recoveries, in USD | 0.00 |
| `LP_NetPrincipalLoss` | Principal lost to charge-off, after recoveries, in USD | 0.00 |
| `LP_NonPrincipalRecoverypayments` | Recovered interest and fees after charge-off, in USD | 0.00 |
| `PercentFunded` | Share of the requested amount that was funded | 0.00 |
| `Recommendations` | Number of recommendations the borrower had when the listing was created | 0.00 |
| `InvestmentFromFriendsCount` | Number of friends who invested in the loan | 0.00 |
| `InvestmentFromFriendsAmount` | Total amount invested by friends, in USD | 0.00 |
| `Investors` | Number of investors who funded the loan | 0.00 |

## Key Points

- On Prosper, people borrow money directly from other investors instead of a bank.
- Each row is a loan, not a person.
- The listings were created between November 2005 and March 2014.
- Loan amounts are between $1,000 and $35,000, and loan terms are 12, 36, or 60 months.
- In practice, this dataset is like two separate datasets. No listings were created between November 2008 and March 2009, and the rating system changed in July 2009: older loans (26%) have a `CreditGrade`, while newer loans (74%) have a `ProsperRating` and a `ProsperScore`.
