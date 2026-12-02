# Task 3: Deep-Dive Analysis & Interactive Dashboard

**ApexPlanet Data Analytics Internship**
**Deep dive:** Customer Segmentation (RFM plus business rules)

| | |
|---|---|
| 📊 **Live dashboard (Tableau Public)** |https://public.tableau.com/app/profile/kartik.a6697/viz/ApexPlanetDatasetDashboard/Dashboard1?publish=yes|
| 🎥 **LinkedIn video demo** | <PASTE LINKEDIN POST LINK> |
| 📄 **Full report** | [Task3_DeepDive_Report.md](Task3_DeepDive_Report.md) |

![Dashboard preview](Dashboard/Screenshots/Dashboard 1.png)

## Objective
Answer a multi-faceted business question, "which customers are worth the most and where are we losing them?", with a deep-dive analysis and an interactive dashboard.

## Dataset
`ApexPlanet_DataAnalytics_Dataset.xlsx`: 1,000 sales orders, 947 customers, 8 cities, 5 categories, 1 Jan 2025 to 1 Jan 2026.

## Core KPIs

| KPI | Formula | Value |
|---|---|---|
| Total revenue | Sum of Total_Sales | ₹13.94 Cr |
| Average order value | Revenue / orders | ₹1.39 L |
| Active customers | Distinct Customer_ID | 947 |
| Repeat customer rate | Customers with 2+ orders / all customers | 5.5% |
| Revenue from repeat customers | Repeat-customer revenue / total revenue | 11.6% |

## Deep dive: customer segmentation
Cohort analysis was not suitable (95% of customers ordered once) and funnel analysis was not possible (no session or click data), so customers were segmented using recency, frequency and spend (RFM) with business rules, checked against K-Means.

| Segment | Customers | Revenue share | Avg spend | Avg days since last order |
|---|---|---|---|---|
| Big Spenders - At Risk | 104 | 23.2% | ₹3.11 L | 270 |
| Lapsed Low-Value | 356 | 22.5% | ₹0.88 L | 274 |
| Big Spenders - Recent | 101 | 22.4% | ₹3.09 L | 82 |
| Recent Low-Value | 334 | 20.3% | ₹0.85 L | 90 |
| Champions | 46 | 11.4% | ₹3.44 L | 100 |
| Loyal Repeaters | 6 | 0.2% | ₹0.56 L | 131 |

## Key findings
- 104 big spenders have not ordered for about 9 months and hold ₹3.2 Cr (23% of revenue). This is the main win-back target.
- Only 5.5% of customers are repeat buyers, and they bring 11.6% of revenue.
- Electronics is 36% of revenue.
- Revenue was flat through 2025, with a dip in August and September.
- Age and gender barely change average order value (within about 5%).

## Recommendations
1. Run a win-back campaign on the at-risk big spenders.
2. Offer recent big spenders an incentive for a second order within 60 days.
3. Use only low-cost email for lapsed low-value customers.
4. Test minimum-basket offers on recent low-value customers.
5. Investigate the August and September dip.

## Dashboard
Built in Tableau Public from `data/orders_with_segments.csv`. Filters: city, category, gender, age group and segment. Clicking a segment filters every chart.

## Repository structure
```
├── README.md
├── Task3_DeepDive_Report.md
├── data/
│   ├── ApexPlanet_DataAnalytics_Dataset.xlsx
│   ├── orders_with_segments.csv
│   └── rfm_segments.csv
├── code/
│   └── customer_segmentation.py
└── dashboard/
    └── screenshots/
```

## How to reproduce
```bash
pip install pandas numpy scikit-learn openpyxl
# copy the xlsx next to the script, or edit the path inside it
python code/customer_segmentation.py
```

## Limitations
- The data looks synthetic (even spread across cities, ages and months), so seasonality is weak.
- One year of data with one order per customer cannot show lifetime value or true churn. "At Risk" means no order for 180+ days.
- Customer IDs are used to identify customers because names repeat across IDs.
