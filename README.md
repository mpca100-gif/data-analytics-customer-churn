# Data Analytics: Customer Churn Analysis

A data analytics project by **Siddharth Singh Sengar** using Python, pandas and matplotlib. It measures customer churn and identifies which customer segments are most likely to leave.

## Business questions

1. What is the overall churn rate?
2. How does churn differ by contract type?
3. Do payment method and tenure affect churn?
4. How do churned customers differ from retained customers in tenure and monthly charges?

## Dataset

`data/customers.csv` contains 30 sample customers with gender, tenure in months, contract type, payment method, monthly charges and a churn flag. It is sample data created for learning, not real customer data, so treat the percentages as a demonstration of method rather than a market estimate.

## Key findings

- **Overall churn:** 11 of 30 customers churned, a churn rate of **36.7%**.
- **Contract matters most:** month-to-month customers churn at **60%** (9 of 15), one-year contracts at **25%** (2 of 8), and two-year contracts at **0%** (0 of 7).
- **Early tenure is risky:** every churned customer in the first-year band left within 12 months; average tenure is only **6.7 months** for churned customers versus **41.6 months** for retained customers.
- **Higher bills churn more:** churned customers pay an average of **85.18** per month versus **56.68** for retained customers.
- **Payment method signal:** electronic-check customers show the highest churn in this sample, while bank transfer and credit card customers are retained.

## Recommendations

1. Offer incentives to move month-to-month customers onto annual contracts.
2. Focus onboarding and support on the first 12 months.
3. Review pricing or add value for high monthly-charge customers.
4. Encourage automatic payment methods such as bank transfer or credit card.

## How the analysis works

`churn_analysis.py` cleans the data with pandas, converts the churn flag to a boolean, bands tenure into groups, and uses `groupby` to calculate churn rate by contract, payment method, tenure band and gender. It saves summary CSV files and a churn-by-contract bar chart to `output/`.

## Run it

```bash
git clone https://github.com/mpca100-gif/data-analytics-customer-churn.git
cd data-analytics-customer-churn
pip install -r requirements.txt
python churn_analysis.py
```

## Project structure

```text
data-analytics-customer-churn/
|-- data/
|   `-- customers.csv
|-- churn_analysis.py
|-- requirements.txt
`-- README.md
```

## What I learnt

Churn-rate calculation, segment analysis with `groupby`, tenure banding with `pd.cut`, comparing churned versus retained customers, and turning analysis into business recommendations.

## Output files

Running `python churn_analysis.py` creates an `output/` folder containing:

- `churned_vs_retained.csv` - average tenure and monthly charges for churned vs retained customers
- `churn_by_contract.csv`, `churn_by_payment_method.csv`, `churn_by_tenure_band.csv` and `churn_by_gender.csv` - customer counts, churned counts and churn rate for each segment
- `churn_by_contract.png` - bar chart of churn rate by contract type (created when matplotlib is available)
