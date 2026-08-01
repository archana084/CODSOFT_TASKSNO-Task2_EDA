# Task 2 - Exploratory Data Analysis: Key Findings

*Auto-generated from the cleaned sales dataset.*

1. Customer age ranges from 18 to 64 (average 39.6); distribution skew = 0.14 (fairly symmetric).
2. Revenue peaked in 2023-06 (₹730,864) and was lowest in 2023-04 (₹177,858).
3. 'Electronics' is the top-performing category, generating ₹2,028,272 in total revenue (18.7% of all sales).
4. The strongest relationship among numeric variables is between 'Quantity' and 'TotalAmount' (correlation = 0.68).
5. 'Age' and 'Price' have 0 and 0 outliers respectively (already capped in Task 1). 'TotalAmount' still shows 24 high-value outliers - these are legitimate large orders (high price x high quantity) rather than data errors.
6. 'Hyderabad' has the highest number of orders (71), making it the most active customer base.
7. The average order value (AOV) is ₹43,341.05.
8. 'Office Chair' is the best-selling product by units sold (38 units).
9. Average order value is higher on Weekends (₹44,560.30 vs ₹42,876.25), suggesting a mild weekday/weekend purchasing pattern.

## Charts generated
- `01_distributions.png`
- `02_monthly_sales_trend.png`
- `03_revenue_by_category.png`
- `04_correlation_heatmap.png`
- `05_price_vs_totalamount.png`
- `06_outlier_boxplots.png`
- `07_top10_products.png`
- `08_weekday_vs_weekend.png`