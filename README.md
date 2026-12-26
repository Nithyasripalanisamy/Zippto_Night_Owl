# Zippto Night Owl – Business Analysis

## Project Overview
This project analyzes night-time delivery performance for Zippto, a 10-minute grocery delivery platform operating across Bengaluru, Mumbai, Gurugram, and Hyderabad.

The objective is to understand night delivery profitability, customer behavior, delivery performance, refunds, and the impact of a free-delivery experiment.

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
└── README.md
```

## Key Business Findings

| Metric | Result |
|---|---:|
| Cleaned delivered orders (all 16 weeks) | 316,981 |
| Night order share since launch | 16.89% |
| Day average order value | ₹575.30 |
| Night average order value | ₹475.08 |
| Day contribution margin/order | ₹97.17 |
| Night contribution margin/order | -₹21.52 |
| Night repeat rate | 85.72% |
| Free-delivery experiment lift | 14.86% |

## Key Insights
- Night orders have a higher on-time delivery percentage than day orders.
- Night delivery has negative contribution margin per order.
- Hyderabad has the most negative night contribution margin per order.
- The free-delivery experiment shows a positive observed lift in night orders per assigned user.

## Dashboard
An interactive Streamlit dashboard provides city and date filters and visualizes delivery performance, order distribution, refunds, and business metrics.

### Run the Dashboard
```bash
pip install -r requirements.txt
streamlit run dashboard/app.py
```

## Reports
- `reports/cfo_memo.md` – Business findings and recommendations.
- `reports/ai_judgement.md` – AI usage, verification, and limitations.

## Note
The experiment lift is an observed result. Statistical significance should be checked before making causal conclusions.
