
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the original dataset
PROJECT_DIR = Path(__file__).resolve().parent
DATA_FILE = PROJECT_DIR / "sample-sales.csv"

df = pd.read_csv(DATA_FILE)

print("\n========== DATA QUALITY AUDIT ==========")

# 2. Convert dates into proper datetime values
df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\nInvalid dates:", df["date"].isna().sum())

# 3. Check for duplicate records
print("Duplicate rows:", df.duplicated().sum())
print("Duplicate order IDs:", df["order_id"].duplicated().sum())

# 4. Check for invalid quantities and prices
print("Quantities <= 0:", (df["quantity"] <= 0).sum())
print("Prices < 0:", (df["unit_price"] < 0).sum())

# 5. Check whether order totals are mathematically correct
expected_total = df["quantity"] * df["unit_price"]
difference = (df["total"] - expected_total).abs()

mismatches = difference > 0.01

print("Order total mismatches:", mismatches.sum())

# 6. Calculate key sales metrics
print("\n========== SALES OVERVIEW ==========")

print("Total orders:", len(df))
print("Total revenue:", round(df["total"].sum(), 2))
print("Average order value:", round(df["total"].mean(), 2))
print("Units sold:", df["quantity"].sum())

# 7. Revenue by month
print("\n========== MONTHLY REVENUE ==========")

monthly_revenue = (
    df.groupby(df["date"].dt.to_period("M"))["total"]
    .sum()
    .sort_index()
)

print(monthly_revenue.round(2).to_string())

# 8. Revenue by product
print("\n========== REVENUE BY PRODUCT ==========")

product_revenue = (
    df.groupby("product")["total"]
    .sum()
    .sort_values(ascending=False)
)

print(product_revenue.round(2).to_string())

# 9. Revenue by region
print("\n========== REVENUE BY REGION ==========")

region_revenue = (
    df.groupby("region")["total"]
    .sum()
    .sort_values(ascending=False)
)

print(region_revenue.round(2).to_string())

# 10. Create and save a monthly revenue chart
monthly_revenue.plot(kind="bar", figsize=(10, 5))

plt.title("Monthly Revenue - Retail Sales")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("monthly_revenue.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

# 11. Create and save a revenue by product chart
product_revenue.plot(
    kind="bar",
    figsize=(12, 6)
)

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("product_revenue.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()


# 12. Create and save a revenue by region chart
region_revenue.plot(
    kind="bar",
    figsize=(10, 5)
)

plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("regional_revenue.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

# 13. Deeper Business Insights

print("\n========== REVENUE BY SALESPERSON ==========")

salesperson_revenue = (
    df.groupby("salesperson")["total"]
    .sum()
    .sort_values(ascending=False)
)

print(salesperson_revenue.round(2).to_string())


print("\n========== UNITS SOLD BY PRODUCT ==========")

product_units = (
    df.groupby("product")["quantity"]
    .sum()
    .sort_values(ascending=False)
)

print(product_units.to_string())


print("\n========== AVERAGE ORDER VALUE BY REGION ==========")

regional_aov = (
    df.groupby("region")["total"]
    .mean()
    .sort_values(ascending=False)
)

print(regional_aov.round(2).to_string())


print("\n========== ANALYSIS COMPLETE ==========")
