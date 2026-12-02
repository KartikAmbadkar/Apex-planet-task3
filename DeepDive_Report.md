# Task 3: Deep-Dive Analysis & Interactive Dashboard

**Deep dive chosen:** Customer Segmentation (RFM plus business rules)
**Data:** ApexPlanet_DataAnalytics_Dataset.xlsx, 1,000 orders, 947 customers, 1 Jan 2025 to 1 Jan 2026
**Live dashboard:** <https://public.tableau.com/app/profile/kartik.a6697/viz/ApexPlanetDatasetDashboard/Dashboard1?publish=yes>

## 1. Why segmentation

| Option | Fits this data? | Reason |
|---|---|---|
| Cohort analysis | Weak | 895 of 947 customers ordered once. Only 52 ever came back, so retention curves have almost no points. |
| Funnel analysis | No | There are no sessions, clicks or cart events. Only completed orders exist. |
| **Segmentation** | **Yes** | Every order has a customer, a date and a value, which is all RFM needs. |

## 2. Core KPIs

| KPI | Formula | Value | Why it matters |
|---|---|---|---|
| Total revenue | Sum of Total_Sales | ₹13.94 Cr | Headline business size. |
| Average order value (AOV) | Revenue / number of orders | ₹1.39 L | Shows basket size, the main lever on revenue here. |
| Active customers | Distinct Customer_ID | 947 | Size of the base we can market to. |
| Repeat customer rate | Customers with 2+ orders / all customers | 5.5% (52) | Measures loyalty. Very low, so the biggest growth gap. |
| Revenue from repeat customers | Revenue of repeat customers / total revenue | 11.6% | Shows how little revenue comes from loyalty today. |

## 3. Method

1. **Cleaning (same rules as Task 1):** 20 missing ages filled with the median (41); 13 missing cities labelled "Unknown". `Order_ID` appears 8 times with different customers, dates and amounts, so these are ID collisions and not duplicate rows. All 1,000 rows are kept.
2. **RFM per customer** (snapshot date 2 Jan 2026):
   - Recency = days since last order. Frequency = number of orders. Monetary = total spend.
   - Frequency is only a repeat flag (1 vs 2+) because 95% of customers have 1 order.
3. **Business-rule segments:**
   - *Champions*: 2+ orders and spend at or above the median customer (about ₹1.12 L)
   - *Loyal Repeaters*: 2+ orders, lower spend
   - *Big Spenders · Recent*: one order, spend in top 25% (about ₹2.14 L or more), last order within 180 days
   - *Big Spenders · At Risk*: same spend, last order more than 180 days ago
   - *Recent Low-Value* and *Lapsed Low-Value*: the rest, split by the same 180-day line
4. **Validation with K-Means** on log-scaled R, F, M. The best silhouette score was 0.66 at k=2 (high-value vs low-value) and 0.40 to 0.46 for k=3 to 6. The data has one real split and weak finer structure, so business rules are used because each segment gets a clear action.

## 4. Findings

| Segment | Customers | Revenue share | Avg spend | Avg days since last order |
|---|---|---|---|---|
| Big Spenders · At Risk | 104 | 23.2% | ₹3.11 L | 270 |
| Lapsed Low-Value | 356 | 22.5% | ₹0.88 L | 274 |
| Big Spenders · Recent | 101 | 22.4% | ₹3.09 L | 82 |
| Recent Low-Value | 334 | 20.3% | ₹0.85 L | 90 |
| Champions | 46 | 11.4% | ₹3.44 L | 100 |
| Loyal Repeaters | 6 | 0.2% | ₹0.56 L | 131 |

- **Win-back list:** 104 big spenders have not ordered for about 9 months and hold ₹3.2 Cr (23% of revenue).
- **Loyalty gap:** repeat buyers are 5.5% of customers and 11.6% of revenue.
- **Top 20% of customers bring 47% of revenue.** Revenue is spread more evenly than a typical 80/20 pattern.
- **Electronics is 36% of revenue** (₹5.08 Cr) and 35% of orders. The other four categories are each 14% to 18%.
- **Revenue was flat across the year.** Monthly revenue sits between ₹0.92 Cr and ₹1.31 Cr with no trend. H2 was 4.2% below H1. The low points were August and September.
- **Age, gender and city explain little.** AOV varies within about 5% across age groups and genders. City AOV ranges from ₹1.23 L (Gaya) to ₹1.54 L (Bengaluru).

## 5. Recommendations

1. Run a win-back campaign on the 104 At Risk big spenders. Even 10% reactivation is about ₹32 L at their average spend.
2. Give the 101 Recent big spenders a second-order offer within 60 days, since a second order is what the business lacks most.
3. Do not spend heavily on Lapsed Low-Value (356 customers, ₹0.88 L each). Use email only.
4. Test minimum-basket offers on Recent Low-Value to lift order size.
5. Investigate the August and September dip before next year's planning.

## 6. Limitations

- The data looks synthetic (even spread across cities, ages and months), so real-world patterns such as seasonality are weak.
- One year of data and one order per customer cannot show lifetime value or true churn. "At Risk" here only means no order for 180+ days.
- Customer names do not match IDs (one ID has up to 3 names), so IDs are treated as the customer.

## 7. Dashboard

Filters: city, category, gender, age group, segment. All KPIs, charts and the segment table update together.
Built as an HTML dashboard with Chart.js. A Power BI or Tableau version can load `rfm_segments.csv` and the cleaned orders file with the same definitions.

## 8. Video script (5 to 7 minutes)

| Time | Show | Say |
|---|---|---|
| 0:00 to 0:30 | Dashboard top | Who you are, the task, the dataset (1,000 orders, 947 customers). |
| 0:30 to 1:30 | KPI strip | The five KPIs, how each is calculated, and why repeat rate is the one to watch. |
| 1:30 to 2:30 | Trend and category charts | Revenue is flat across 2025. Electronics is 36% of revenue. |
| 2:30 to 3:15 | Report, section 1 | Why cohort and funnel analysis did not fit, and why segmentation did. |
| 3:15 to 5:00 | Segment chart and table | How segments are defined. Point at Big Spenders · At Risk (₹3.2 Cr, 270 days). Show the filter by city, then by segment. |
| 5:00 to 6:00 | Recommendations | The win-back list, the second-order offer, the low-value segment to ignore. |
| 6:00 to 6:30 | Limitations | Synthetic-looking data, one order per customer, what you would do with more data. |
