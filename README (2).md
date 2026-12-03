# PLP Data Analytics – Week 3 Assignment

**Author:** Opolot Nelson  
**Course:** PLP Data Analytics  
**Repository:** plp-da-a3-duka-sales-and-agent-cleanup

## Project Overview

This project contains two data analytics exercises:

1. Duka Sales Exploration and Analysis.
2. Mobile Money Agent Network Data Cleaning and Analysis.

## Part 1: Duka Sales Exploration

The Duka Electronics dataset contains 1,000 sales records covering five branches, five products and three sales channels.

The analysis covers:
- Dataset inspection and exploration.
- Creation of revenue, month, weekday, weekend and price-band columns.
- Branch and product performance analysis.
- Weekday and weekend sales comparison.
- Monthly revenue analysis.
- Filtering premium online orders from Nairobi and Mombasa.
- Excel analysis using SUMIFS, XLOOKUP and a pivot-style summary.

### Duka Executive Summary

- The Duka dataset contained 1,000 orders generating total revenue of KES 71,792,500.
- Nairobi was the leading branch, generating KES 26,106,100 in revenue.
- Laptop was the leading product by revenue, generating KES 41,535,000.
- April was the best-performing month, recording KES 13,518,300 in revenue.
- There were 83 qualifying premium online orders from Nairobi and Mombasa, generating KES 10,218,000.

## Part 2: Mobile Money Agent Network Clean-Up

The agent network dataset contains 20 agent records and 612 original transaction records.

The cleaning process:
- Identified and removed duplicate transaction records.
- Standardised inconsistent transaction types.
- Converted transaction amounts into numeric values.
- Imputed missing or invalid amounts using the median.
- Standardised transaction dates.
- Detected and flagged potential outliers using the IQR method.
- Identified unknown agent identifiers and retained those records with county classified as Unknown.
- Produced county and weekly transaction summaries.

### Cleaning Results

- Original transaction records: 612
- Cleaned transaction records: 600
- Duplicate records removed: 12
- Transactions with imputed amounts: 20
- Transactions flagged as outliers: 53
- Transactions with unknown agents: 7

## Project Files

- `generate_data.py` – Generates the original datasets.
- `duka_sales_exploration.ipynb` – Duka sales exploration and analysis.
- `agent_cleanup.ipynb` – Agent network audit, cleaning and analysis.
- `cleaning_pipeline.py` – Reusable data cleaning functions.
- `requirements.txt` – Required Python libraries.
- `premium_online_coast_capital.csv` – Filtered premium online orders.
- `duka_branch_summary.xlsx` – Excel sales analysis workbook.
- `agent_data_quality_audit.csv` – Initial data quality audit.
- `agent_transactions_clean.csv` – Cleaned transaction dataset.
- `agent_cleaning_log.csv` – Cleaning actions and affected records.
- `county_transaction_summary.csv` – County and transaction type summary.
- `weekly_county_transactions.csv` – Weekly transaction volume by county.

## How to Run the Project

1. Install the required libraries using `pip install -r requirements.txt`.
2. Run `python generate_data.py` to generate the datasets.
3. Open `duka_sales_exploration.ipynb` and run its cells from top to bottom.
4. Open `agent_cleanup.ipynb` and run its cells from top to bottom.
5. The cleaning module is imported from `cleaning_pipeline.py` and applied to the transaction dataset.

## Data Privacy and Protection

The project discusses responsible handling of financial and personal data in line with applicable data protection principles, including Kenya's Data Protection Act, 2019. Recommended measures include data minimisation, access controls, encryption, pseudonymisation and appropriate data retention.

## Conclusion

The project demonstrates practical data exploration, transformation, quality auditing, cleaning, validation, aggregation and reporting using Python, Pandas and Excel.
