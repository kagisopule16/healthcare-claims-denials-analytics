# Healthcare Claims & Denials Analytics

## Project Overview

This project analyses healthcare claims data to identify claim denial patterns, payer performance, payment turnaround times, and potential revenue impacts.

The goal is to use data analytics to uncover operational issues and provide insights that could help healthcare providers improve their claims submission and revenue cycle management processes.

**Important:** This project uses synthetic healthcare claims data for educational and portfolio purposes. It does not contain real patient information.

## Tools & Technologies

- Python – Data cleaning, validation, exploratory data analysis, and visualisation
- SQL (SQLite) – Data querying and analysis
- Power BI – Interactive dashboards and reporting
- Microsoft Excel – Data analysis and pivot tables

## Project Objectives

- Analyse healthcare claim volumes and statuses.
- Calculate denial rates by payer.
- Identify the most common claim denial reasons.
- Analyse billed amounts associated with denied claims.
- Compare average payment turnaround times across payers.
- Explore the relationship between prior authorisation turnaround time and claim denials.

## Key Findings

- 5,000 claims were analysed.
- 422 claims had a status of Denied, representing an 8.44% denial rate.
- Missing prior authorisation or precertification information (CO-197) was the leading denial reason, accounting for 120 denied claims.
- State Medicaid FL had the highest denial rate at 14.05%.
- State Medicaid TX had the longest average payment turnaround time at approximately 50.48 days.
- Denied claims represented approximately $1.16 million in billed amounts.

These billed amounts represent claims currently marked as denied, not necessarily permanent revenue losses.

## Dashboard Pages

1. Claims Overview – Overall claim volumes, denial rates, and financial performance.
2. Denial Analysis – Denial reasons, financial impact, and prior authorisation analysis.
3. Payer Performance – Comparison of payer denial rates and payment turnaround times.

## Project Structure

- `01_Data` – Raw and cleaned datasets
- `02_Python` – Python analysis scripts
- `03_SQL` – SQL queries
- `04_Excel` – Excel analysis
- `05_PowerBI` – Power BI dashboard
- `06_Reports` – Project documentation and reports
- `07_Screenshots` – Dashboard screenshots

## Disclaimer

All data used in this project is synthetic and created for educational and portfolio demonstration purposes. Findings should not be interpreted as actual healthcare industry performance or clinical conclusions.

## Dashboard Preview

### Claims Overview

![Claims Overview](07_Screenshots/PowerBI_01_Claims_Overview.png)

### Denial Analysis

![Denial Analysis](07_Screenshots/PowerBI_02_Denial_Analysis.png)

### Payer Performance

![Payer Performance](07_Screenshots/PowerBI_03_Payer_Performance.png).
