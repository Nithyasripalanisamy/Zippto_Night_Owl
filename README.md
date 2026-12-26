# Zippto Night Owl – Business Analysis

## Project Overview

This project analyzes night-time delivery performance for Zippto, a 10-minute grocery delivery platform operating across Bengaluru, Mumbai, Gurugram, and Hyderabad.

The objective is to understand night delivery profitability, customer behavior, delivery performance, refunds, and the impact of a free-delivery experiment.

## Live Dashboard

Explore the interactive Streamlit dashboard:

**[Open Zippto Night Owl Dashboard](https://zipptonightowl-ekxmxnq3ebhvvvbr9bh45f.streamlit.app/)**

## Tools & Technologies

- Python
- Pandas and NumPy
- SQL (SQLite)
- Streamlit
- Matplotlib
- Jupyter Notebook

## Project Structure

```text
Zippto_Night_Owl/
├── dataset/
│   ├── orders.csv
│   ├── customers.csv
│   ├── stores.csv
│   ├── riders.csv
│   ├── experiment_assignment.csv
│   ├── cost_sheet.json
│   └── cost_rider_by_hour.csv
├── notebooks/
│   └── 01_data_cleaning.ipynb
├── src/
│   └── analysis_queries.sql
├── dashboard/
│   └── app.py
├── reports/
│   ├── cfo_memo.md
│   └── ai_judgement.md
├── output/
├── delivered_orders.zip
├── requirements.txt
└── README.md
```

## Key Business Findings

| Metric | Result |
|---|---:|
| Cleaned delivered orders (all 16 weeks) | 316,981 |
| Night order share since launch | 16.89% |
| Day average order value | ₹575.30 |
| Night average order value | ₹475.08 |
| Day on-time delivery | 66.58% |
| Night on-time delivery | 80.31% |
| Day contribution margin/order | ₹97.17 |
| Night contribution margin/order | -₹21.52 |
| Night repeat rate | 85.72% |
| Free-delivery experiment lift | 14.86% |

## Key Insights

- Night orders have a higher on-time delivery percentage than day orders.
- Night delivery has negative contribution margin per order.
- Hyderabad has the most negative night contribution margin per order at -₹52.14.
- Night orders have a higher refund rate than day orders.
- The free-delivery experiment shows a positive observed lift in night orders per assigned user.
- Statistical significance should be checked before making causal conclusions.

## Dashboard Features

The interactive Streamlit dashboard includes:

- Year filter
- City filter
- Start date and end date filters
- Day vs Night order comparison
- On-time delivery performance
- City-wise delivered orders
- Night repeat rate
- Free-delivery experiment results
- Contribution margin
- Refund rate

## Data Cleaning

The raw data was processed to:

- Remove duplicate records.
- Exclude test and cancelled orders from delivered-order analysis.
- Standardize city names.
- Convert UTC timestamps into IST.
- Separate delivered orders and refund records.
- Classify orders into Day and Night categories.

## Run the Dashboard Locally

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run dashboard/app.py
```

The dashboard reads cleaned delivered orders from `delivered_orders.zip`.

## Reports

- `reports/cfo_memo.md` – Business findings and recommendations for the CFO.
- `reports/ai_judgement.md` – AI usage, verification process, and limitations.

## Conclusion

The analysis shows that night delivery has strong customer repeat behavior and better on-time performance, but currently generates negative contribution margin per order.

Cost optimization and city-level performance improvements are important before expanding night delivery operations.

The experiment lift is an observed result. Statistical significance should be checked before making causal conclusions.
