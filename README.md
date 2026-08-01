# CODSOFT Data Analytics Internship — Task 2
## Exploratory Data Analysis (EDA)

This project is my submission for **Task 2** of the CodSoft Data Analytics
Virtual Internship. It explores the dataset that was cleaned in **Task 1**
(`cleaned_sales_data.csv`) to uncover distributions, trends, relationships
between variables, and answers to key business questions.

## What this project does

| Step | Description |
|------|-------------|
| 1 | Load the cleaned dataset and examine its features with descriptive statistics |
| 2 | Explore **distributions** of Age, Price, and Total Order Amount |
| 3 | Identify **trends** — monthly revenue trend, revenue by product category |
| 4 | Explore **relationships** between variables — correlation heatmap, Price vs Total Amount scatter plot |
| 5 | Detect **outliers and unusual patterns** using boxplots and the IQR method |
| 6 | Use summary statistics to answer **key business questions** (top city, average order value, gender split, best-selling product) |
| 7 (Bonus) | Auto-generate a short **findings report** (`reports/eda_findings_report.md`) |

### Extra features added beyond the task brief
- **Automated "Key Business Insights" generator** — instead of manually typing
  findings, the notebook computes them dynamically from the live data (e.g.
  "'Electronics' is the top category, generating 18.7% of all revenue").
  If the dataset changes, the insights update automatically.
- **Weekday vs weekend purchasing pattern analysis** — compares average order
  value and order volume between weekdays and weekends.

## Key findings (auto-generated — see `reports/eda_findings_report.md` for the full list)

- Electronics is the top-performing category by revenue
- Hyderabad has the highest number of orders
- Average Order Value (AOV) is calculated and reported
- `Quantity` and `TotalAmount` show the strongest correlation among numeric variables
- Average order value is slightly higher on weekends

## Project structure

```
CODSOFT_TASK2_EDA/
├── data/
│   └── cleaned_sales_data.csv           # input (output of Task 1)
├── notebook/
│   └── Task2_Exploratory_Data_Analysis.ipynb  # step-by-step notebook (with charts + outputs)
├── reports/
│   ├── figures/                         # all 8 charts saved as PNGs
│   └── eda_findings_report.md           # bonus: auto-generated findings report
├── eda.py                               # standalone script version (same logic)
├── requirements.txt
└── README.md
```

## How to run

```bash
pip install -r requirements.txt

# Option 1: run the script (regenerates all charts + the findings report)
python eda.py

# Option 2: open the notebook
jupyter notebook notebook/Task2_Exploratory_Data_Analysis.ipynb
```

## Charts generated

1. `01_distributions.png` — Age, Price, Total Amount distributions
2. `02_monthly_sales_trend.png` — revenue trend over time
3. `03_revenue_by_category.png` — revenue by product category
4. `04_correlation_heatmap.png` — relationships between numeric variables
5. `05_price_vs_totalamount.png` — scatter plot by category
6. `06_outlier_boxplots.png` — outlier detection
7. `07_top10_products.png` — best-selling products by revenue
8. `08_weekday_vs_weekend.png` — weekday vs weekend spending pattern

---
*Part of the CodSoft Data Analytics Virtual Internship — [codsoft.in](https://www.codsoft.in)*
#codsoft #internship #dataanalytics
