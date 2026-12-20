# Sales & Revenue Performance Analysis

**Author:** Vishal Hiwale | Data Analyst  
**Tools:** Python · Pandas · NumPy · Matplotlib · Seaborn · Power BI  
**Dataset:** 150 sales transactions across 2023–2024

---

## Project Overview

End-to-end sales performance analysis covering revenue trends, regional performance, category profitability, and salesperson rankings. Built to demonstrate real-world data analyst skills including data cleaning, EDA, KPI calculation, and dashboard development.

---

## Key KPIs

| Metric | Value |
|--------|-------|
| Total Revenue | ₹42.4 Lakh |
| Total Profit | ₹11.8 Lakh |
| Avg Profit Margin | 33.8% |
| Total Orders | 150 |
| Avg Order Value | ₹28,262 |

---

## Key Insights

- **Electronics** is the top revenue category contributing ₹25.6L (60% of total revenue)
- **East region** leads all regions with ₹16.5L in revenue
- **Clothing** has the highest profit margin at 41.2% despite lower revenue volume
- **Monthly trends** show consistent growth with seasonal peaks in Q3
- **Discount impact:** Orders with 15% discount show reduced margins — recommend capping at 10%

---

## Project Structure

```
sales-revenue-analysis/
│
├── sales_data.csv          # Raw dataset (150 records)
├── sales_eda.py            # Main EDA script
├── sales_eda_dashboard.png # Dashboard visualization
├── sales_eda_analysis.png  # Deep dive charts
└── README.md               # This file
```

---

## How to Run

```bash
# 1. Clone the repository
git clone https://github.com/vishalhiwale/sales-revenue-analysis.git
cd sales-revenue-analysis

# 2. Install dependencies
pip install pandas numpy matplotlib seaborn

# 3. Run the EDA
python sales_eda.py
```

---

## Power BI Dashboard

The same dataset is used to build an interactive Power BI dashboard with:
- KPI cards (Revenue, Profit, Margin %, AOV)
- Monthly revenue trend line chart
- Region-wise performance bar chart
- Category breakdown with slicers
- Time intelligence: MoM and YoY comparisons

**DAX Measures used:**
```
Total Revenue = SUM(sales_data[Revenue])
Total Profit = SUM(sales_data[Profit])
Profit Margin % = DIVIDE([Total Profit], [Total Revenue], 0) * 100
Avg Order Value = DIVIDE([Total Revenue], DISTINCTCOUNT(sales_data[Order_ID]))
MoM Growth = 
  VAR current = [Total Revenue]
  VAR previous = CALCULATE([Total Revenue], DATEADD('Calendar'[Date], -1, MONTH))
  RETURN DIVIDE(current - previous, previous, 0) * 100
```

---

## Skills Demonstrated

`Python` `Pandas` `NumPy` `Matplotlib` `Seaborn` `Data Cleaning` `EDA`  
`KPI Analysis` `Data Visualization` `Power BI` `DAX` `Business Intelligence`

---

## Connect

**LinkedIn:** linkedin.com/in/vishalhiwale  
**Email:** vishalh3104@gmail.com
