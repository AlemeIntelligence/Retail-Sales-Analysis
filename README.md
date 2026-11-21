# Retail Sales Analysis

## Project Overview

This project analyzes a simulated retail sales dataset covering January to June 2026. The objective is to evaluate sales performance, identify revenue trends, examine product demand, and uncover regional and salesperson performance insights.

The analysis uses Python to transform raw sales data into meaningful business insights that can support data-driven decision-making.

## Tools & Technologies

- Python
- Pandas
- Matplotlib
- Visual Studio Code

## Dataset Information

The dataset contains 240 sales orders and the following fields:

- Order ID
- Date
- Product
- Quantity
- Unit Price
- Total
- Region
- Salesperson

## Data Quality Checks

The dataset was assessed for:

- Missing or invalid dates
- Duplicate records
- Duplicate order IDs
- Invalid quantities
- Negative unit prices
- Incorrect order totals

**Result:** All six data quality checks passed with zero issues detected.

## Key Performance Indicators (KPIs)

| Metric | Result |
|---|---:|
| Total Orders | 240 |
| Total Revenue | 142,437.14 |
| Average Order Value | 593.49 |
| Units Sold | 1,108 |

## Key Findings

### 1. Monthly Revenue Performance

- June recorded the highest monthly revenue at 36,723.17.
- February recorded the lowest monthly revenue at 13,788.89.
- Revenue increased by approximately 47.6% from May to June.

### 2. Product Performance

- Laptop Stand generated the highest revenue at 18,713.90.
- Laptop Stand also recorded the highest unit sales at 133 units.
- Webcam 1080p ranked second in revenue at 16,809.84.

### 3. Regional Performance

- Central generated the highest total revenue at 30,787.94.
- South recorded the highest average order value at 716.27.
- East had the lowest average order value at 509.34.

### 4. Salesperson Performance

- Priya Herrera generated the highest revenue at 28,195.51.
- Chen Bennett recorded the lowest revenue at 20,517.66.

## Business Recommendations

Based on the findings:

1. **Inventory Planning:** Monitor demand for Laptop Stands and other high-performing products to support stock planning.
2. **Regional Strategy:** Investigate why South has a higher average order value and identify opportunities to improve order values in other regions.
3. **Sales Performance:** Examine the sales strategies and product mix associated with the highest-performing salesperson.
4. **Revenue Monitoring:** Investigate the factors behind June's revenue increase to determine whether the performance can be sustained.

## Visualizations

The project includes three visualizations:

- Monthly Revenue Analysis — `monthly_revenue.png`
- Revenue by Product — `product_revenue.png`
- Revenue by Region — `regional_revenue.png`

## Project Structure

```text
retail-sales-analysis/
│
├── analysis.py
├── sample-sales.csv
├── monthly_revenue.png
├── product_revenue.png
├── regional_revenue.png
└── README.md
```

## How to Run the Project

1. Clone or download the project.
2. Install the required libraries:

```bash
pip install pandas matplotlib
```

3. Run the analysis:

```bash
python analysis.py
```

## Limitations

- The dataset is simulated and does not represent actual company transactions.
- The analysis measures revenue, not profit, because cost data is unavailable.
- The dataset covers only six months.
- The findings identify patterns but do not establish the causes behind sales performance.

## Conclusion

This project demonstrates practical data analytics skills, including data loading, data quality validation, exploratory data analysis, KPI calculation, business insight generation, and data visualization using Python.

The objective is to transform raw data into understandable findings and actionable business recommendations.