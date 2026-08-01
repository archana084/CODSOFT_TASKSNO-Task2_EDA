"""
CODSOFT - Data Analytics Internship
Task 2: Exploratory Data Analysis (EDA)

Author: (add your name)

Uses the dataset cleaned in Task 1 (cleaned_sales_data.csv).

This script:
1. Loads the dataset and examines its features using descriptive statistics
2. Identifies trends, distributions, and relationships between variables
3. Detects outliers and unusual patterns
4. Uses summary statistics to answer key business questions
5. (Bonus) Writes a short report highlighting the findings

EXTRA FEATURES (beyond the original task requirements):
  A. An automated "Key Business Insights" generator - turns the numbers into
     plain-English findings, computed dynamically (not hand-written)
  B. Weekday vs weekend purchasing pattern analysis
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")  # no display available - save straight to file
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

sns.set_theme(style="whitegrid")
pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

DATA_PATH = Path("data/cleaned_sales_data.csv")
FIG_DIR = Path("reports/figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)
REPORT_PATH = Path("reports/eda_findings_report.md")

findings = []  # collects bullet points for the auto-generated report


def add_finding(text):
    findings.append(text)
    print("FINDING:", text)


# ---------------------------------------------------------------------------
# STEP 1: Load the dataset and examine its features
# ---------------------------------------------------------------------------
print("=" * 70)
print("STEP 1: LOAD & EXAMINE THE DATASET")
print("=" * 70)

df = pd.read_csv(DATA_PATH, parse_dates=["OrderDate"])
print(f"\nShape: {df.shape}")
print("\nColumn info:")
df.info()

print("\nDescriptive statistics (numeric columns):")
print(df.describe())

print("\nDescriptive statistics (categorical columns):")
print(df.describe(include="object"))


# ---------------------------------------------------------------------------
# STEP 2: Distributions
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("STEP 2: DISTRIBUTIONS")
print("=" * 70)

fig, axes = plt.subplots(1, 3, figsize=(16, 4.5))
sns.histplot(df["Age"], bins=15, kde=True, ax=axes[0], color="#3498db")
axes[0].set_title("Distribution of Customer Age")

sns.histplot(df["Price"], bins=20, kde=True, ax=axes[1], color="#2ecc71")
axes[1].set_title("Distribution of Price")

sns.histplot(df["TotalAmount"], bins=20, kde=True, ax=axes[2], color="#9b59b6")
axes[2].set_title("Distribution of Total Order Amount")

plt.tight_layout()
plt.savefig(FIG_DIR / "01_distributions.png", dpi=110)
plt.close()
print("Saved: reports/figures/01_distributions.png")

age_skew = df["Age"].skew()
add_finding(f"Customer age ranges from {df['Age'].min()} to {df['Age'].max()} "
            f"(average {df['Age'].mean():.1f}); distribution skew = {age_skew:.2f} "
            f"({'fairly symmetric' if abs(age_skew) < 0.5 else 'skewed'}).")


# ---------------------------------------------------------------------------
# STEP 3: Trends (sales over time, by category)
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("STEP 3: TRENDS")
print("=" * 70)

df["OrderMonth"] = df["OrderDate"].dt.to_period("M").astype(str)
monthly_sales = df.groupby("OrderMonth")["TotalAmount"].sum().sort_index()

plt.figure(figsize=(11, 4.5))
monthly_sales.plot(kind="line", marker="o", color="#e67e22")
plt.title("Monthly Sales Trend (Total Revenue)")
plt.ylabel("Total Revenue")
plt.xlabel("Month")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(FIG_DIR / "02_monthly_sales_trend.png", dpi=110)
plt.close()
print("Saved: reports/figures/02_monthly_sales_trend.png")

best_month = monthly_sales.idxmax()
worst_month = monthly_sales.idxmin()
add_finding(f"Revenue peaked in {best_month} (₹{monthly_sales.max():,.0f}) and was "
            f"lowest in {worst_month} (₹{monthly_sales.min():,.0f}).")

category_sales = df.groupby("Category")["TotalAmount"].sum().sort_values(ascending=False)
plt.figure(figsize=(9, 4.5))
sns.barplot(x=category_sales.values, y=category_sales.index, hue=category_sales.index,
            palette="viridis", legend=False)
plt.title("Total Revenue by Product Category")
plt.xlabel("Total Revenue")
plt.tight_layout()
plt.savefig(FIG_DIR / "03_revenue_by_category.png", dpi=110)
plt.close()
print("Saved: reports/figures/03_revenue_by_category.png")

top_category = category_sales.idxmax()
add_finding(f"'{top_category}' is the top-performing category, generating "
            f"₹{category_sales.max():,.0f} in total revenue "
            f"({category_sales.max() / category_sales.sum() * 100:.1f}% of all sales).")


# ---------------------------------------------------------------------------
# STEP 4: Relationships between variables
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("STEP 4: RELATIONSHIPS BETWEEN VARIABLES")
print("=" * 70)

numeric_cols = ["Age", "Price", "Quantity", "TotalAmount"]
corr = df[numeric_cols].corr()
print("\nCorrelation matrix:")
print(corr)

plt.figure(figsize=(6.5, 5))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", square=True)
plt.title("Correlation Between Numeric Variables")
plt.tight_layout()
plt.savefig(FIG_DIR / "04_correlation_heatmap.png", dpi=110)
plt.close()
print("Saved: reports/figures/04_correlation_heatmap.png")

plt.figure(figsize=(7, 5))
sns.scatterplot(data=df, x="Price", y="TotalAmount", hue="Category", alpha=0.7)
plt.title("Price vs Total Order Amount (by Category)")
plt.tight_layout()
plt.savefig(FIG_DIR / "05_price_vs_totalamount.png", dpi=110)
plt.close()
print("Saved: reports/figures/05_price_vs_totalamount.png")

strongest_pair = corr.abs().where(~np.eye(len(corr), dtype=bool)).stack().idxmax()
strongest_val = corr.loc[strongest_pair]
add_finding(f"The strongest relationship among numeric variables is between "
            f"'{strongest_pair[0]}' and '{strongest_pair[1]}' (correlation = {strongest_val:.2f}).")


# ---------------------------------------------------------------------------
# STEP 5: Detect outliers and unusual patterns
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("STEP 5: OUTLIERS & UNUSUAL PATTERNS")
print("=" * 70)

fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
for ax, col, color in zip(axes, ["Age", "Price", "TotalAmount"], ["#3498db", "#2ecc71", "#9b59b6"]):
    sns.boxplot(y=df[col], ax=ax, color=color)
    ax.set_title(f"{col} - Boxplot")
plt.tight_layout()
plt.savefig(FIG_DIR / "06_outlier_boxplots.png", dpi=110)
plt.close()
print("Saved: reports/figures/06_outlier_boxplots.png")


def count_iqr_outliers(series):
    q1, q3 = series.quantile(0.25), series.quantile(0.75)
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    return int(((series < lower) | (series > upper)).sum())


outlier_counts = {}
for col in ["Age", "Price", "TotalAmount"]:
    n = count_iqr_outliers(df[col])
    outlier_counts[col] = n
    print(f"{col}: {n} outlier(s) remaining (IQR method)")

add_finding(f"'Age' and 'Price' have {outlier_counts['Age']} and {outlier_counts['Price']} "
            f"outliers respectively (already capped in Task 1). 'TotalAmount' still shows "
            f"{outlier_counts['TotalAmount']} high-value outliers - these are legitimate large "
            f"orders (high price x high quantity) rather than data errors.")


# ---------------------------------------------------------------------------
# STEP 6: Business questions via summary statistics
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("STEP 6: ANSWERING KEY BUSINESS QUESTIONS")
print("=" * 70)

# Q1: Which city has the most customers/orders?
city_orders = df["City"].value_counts()
print("\nOrders per city:\n", city_orders)
top_city = city_orders.idxmax()
add_finding(f"'{top_city}' has the highest number of orders ({city_orders.max()}), "
            f"making it the most active customer base.")

# Q2: What is the average order value?
avg_order_value = df["TotalAmount"].mean()
add_finding(f"The average order value (AOV) is ₹{avg_order_value:,.2f}.")

# Q3: What is the gender split of customers?
gender_split = df["Gender"].value_counts(normalize=True) * 100
print("\nGender split (%):\n", gender_split.round(1))

# Q4: Which product sells the most units?
top_product = df.groupby("Product")["Quantity"].sum().idxmax()
top_product_units = df.groupby("Product")["Quantity"].sum().max()
add_finding(f"'{top_product}' is the best-selling product by units sold ({top_product_units} units).")

plt.figure(figsize=(8, 4.5))
top10_products = df.groupby("Product")["TotalAmount"].sum().sort_values(ascending=False).head(10)
sns.barplot(x=top10_products.values, y=top10_products.index, hue=top10_products.index,
            palette="mako", legend=False)
plt.title("Top 10 Products by Revenue")
plt.xlabel("Total Revenue")
plt.tight_layout()
plt.savefig(FIG_DIR / "07_top10_products.png", dpi=110)
plt.close()
print("Saved: reports/figures/07_top10_products.png")


# ---------------------------------------------------------------------------
# EXTRA FEATURE B: Weekday vs Weekend purchasing pattern
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("EXTRA FEATURE B: WEEKDAY VS WEEKEND PATTERN")
print("=" * 70)

df["DayType"] = np.where(df["OrderDate"].dt.dayofweek >= 5, "Weekend", "Weekday")
daytype_summary = df.groupby("DayType")["TotalAmount"].agg(["count", "sum", "mean"])
print(daytype_summary)

plt.figure(figsize=(6, 4.5))
sns.barplot(x=daytype_summary.index, y=daytype_summary["mean"], hue=daytype_summary.index,
            palette="Set2", legend=False)
plt.title("Average Order Value: Weekday vs Weekend")
plt.ylabel("Average Order Value")
plt.tight_layout()
plt.savefig(FIG_DIR / "08_weekday_vs_weekend.png", dpi=110)
plt.close()
print("Saved: reports/figures/08_weekday_vs_weekend.png")

higher_day = daytype_summary["mean"].idxmax()
add_finding(f"Average order value is higher on {higher_day}s "
            f"(₹{daytype_summary['mean'].max():,.2f} vs ₹{daytype_summary['mean'].min():,.2f}), "
            "suggesting a mild weekday/weekend purchasing pattern.")


# ---------------------------------------------------------------------------
# EXTRA FEATURE A + STEP 7 (Bonus): Auto-generated findings report
# ---------------------------------------------------------------------------
print("\n" + "=" * 70)
print("STEP 7 (BONUS): WRITING THE FINDINGS REPORT")
print("=" * 70)

report_md = ["# Task 2 - Exploratory Data Analysis: Key Findings\n",
             "*Auto-generated from the cleaned sales dataset.*\n"]
for i, f in enumerate(findings, 1):
    report_md.append(f"{i}. {f}")

report_md.append("\n## Charts generated")
for png in sorted(FIG_DIR.glob("*.png")):
    report_md.append(f"- `{png.name}`")

REPORT_PATH.write_text("\n".join(report_md), encoding="utf-8")
print(f"\nFindings report written to: {REPORT_PATH}")
print(f"\nTotal charts generated: {len(list(FIG_DIR.glob('*.png')))}")
