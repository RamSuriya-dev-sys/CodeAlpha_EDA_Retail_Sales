# Retail Sales Exploratory Data Analysis (EDA) — Summary Report

**Internship:** CodeAlpha Data Analytics Internship — Task 2  
**Dataset:** Supermarket Sales (`data/raw/supermarket_sales.csv`)  
**Period Covered:** January 1, 2019 – March 30, 2019 (Q1 2019, 89 days)  
**Sample Size:** 1,000 transactions across 17 original columns (21 columns after cleaning and temporal feature extraction)

---

## 1. Executive Summary

An exploratory analysis of 1,000 supermarket transactions across three branches (**Branch A – Yangon**, **Branch B – Mandalay**, **Branch C – Naypyitaw**) reveals total Q1 2019 sales revenue of **\$322,966.75** (including 5% tax), total gross income of **\$15,379.37**, and **5,510 total units sold**. The average invoice total is **\$322.97** (median **\$253.85**), and the average customer satisfaction rating is **6.97 / 10.0**.

Revenue performance is relatively balanced across cities and product lines, with clear operational opportunities in **basket-size expansion, category-targeted promotions, Mandalay customer experience improvements, loyalty program differentiation, and peak-hour staffing**.

---

## 2. Data Quality & Cleaning Summary

- **Completeness:** 0 missing values across all 17 columns.
- **Uniqueness:** 0 duplicate rows and 0 duplicate `Invoice ID` values.
- **Consistency:** All categorical labels (`Branch`, `City`, `Customer type`, `Gender`, `Product line`, `Payment`) are consistently spelled without whitespace anomalies. Arithmetic relationships (`cogs = Unit price * Quantity`, `Tax 5% = 0.05 * cogs`, `Total = cogs + Tax 5%`) hold across all 1,000 rows.
- **Type Conversions & Feature Engineering:** Converted `Date` from text to `datetime64` and extracted `Hour`, `Time_of_Day`, `Month_Name`, and `Day_of_Week`.
- **Outlier Treatment:** The IQR method flagged 9 high-value invoices (`Total > \$991.74`, max `\$1,042.65`, `0.9%` of records). Inspection confirmed every flagged row represents a legitimate purchase of 10 high-priced items (`\$94–\$100` unit price). All 1,000 records were retained and exported to `data/processed/cleaned_sales.csv`.

---

## 3. Key Quantitative Findings

### 3.1 Overall KPIs
| Metric | Value |
| :--- | :--- |
| Total Revenue (incl. 5% tax) | \$322,966.75 |
| Total Gross Income | \$15,379.37 |
| Total Units Sold | 5,510 |
| Mean Invoice Value | \$322.97 (std: \$245.89) |
| Median Invoice Value | \$253.85 (range: \$10.68 – \$1,042.65) |
| Mean Customer Rating | 6.97 / 10.0 (median: 7.00, std: 1.72) |

### 3.2 Product Line Performance
| Product Line | Transactions | Units Sold | Total Revenue | Avg Invoice | Avg Rating |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Food and beverages** | 174 | 952 | \$56,144.84 | \$322.67 | 7.11 |
| **Sports and travel** | 166 | 920 | \$55,122.83 | \$332.07 | 6.92 |
| **Electronic accessories** | 170 | 971 | \$54,337.53 | \$319.63 | 6.92 |
| **Fashion accessories** | 178 | 902 | \$54,305.90 | \$305.09 | 7.03 |
| **Home and lifestyle** | 160 | 911 | \$53,861.91 | \$336.64 | 6.84 |
| **Health and beauty** | 152 | 854 | \$49,193.74 | \$323.64 | 7.00 |

### 3.3 City & Branch Performance
| Branch & City | Transactions | Units Sold | Total Revenue | Avg Invoice | Avg Rating |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Branch C – Naypyitaw** | 328 | 1,831 | \$110,568.71 | \$337.10 | 7.07 |
| **Branch A – Yangon** | 340 | 1,859 | \$106,200.37 | \$312.35 | 7.03 |
| **Branch B – Mandalay** | 332 | 1,820 | \$106,197.67 | \$319.87 | 6.82 |

### 3.4 Customer Segments & Payment Preferences
- **Payment Methods:** **Ewallet** (`345` tx, `34.5%`, `\$109,993.11`) and **Cash** (`344` tx, `34.4%`, `\$112,206.57`) lead **Credit card** (`311` tx, `31.1%`, `\$100,767.07`). Yangon favors Ewallet (`126` tx), whereas Naypyitaw favors Cash (`124` tx).
- **Customer Type:** **Members** (`501` tx, `\$164,223.44`, avg `\$327.79`) vs. **Normal** (`499` tx, `\$158,743.30`, avg `\$318.12`). Welch's t-test and a 10,000-iteration permutation test show this spend difference is **not statistically significant** (`p = 0.537`).
- **Gender:** **Female** (`501` tx, `\$167,882.92`, avg `\$335.10`) vs. **Male** (`499` tx, `\$155,083.82`, avg `\$310.79`). Overall mean spend difference is not statistically significant (`p = 0.118`), but category preferences diverge sharply: Female shoppers spent substantially more on **Food and beverages** (`\$33,170.92` vs. `\$22,973.93`) and **Fashion accessories** (`\$30,437.40` vs. `\$23,868.50`), whereas Male shoppers spent substantially more on **Health and beauty** (`\$30,632.75` vs. `\$18,560.99`).

### 3.5 Temporal Sales Patterns
- **Monthly:** January (`\$116,291.87`, `352` tx) > March (`\$109,455.51`, `345` tx) > February (`\$97,219.37`, `303` tx across 28 days).
- **Day of Week:** **Saturday** peaks (`\$56,120.81`, `164` tx), followed by **Tuesday** (`\$51,482.25`, `158` tx); **Monday** is slowest (`\$37,899.08`, `125` tx).
- **Hour of Day:** **19:00 (7 PM)** is the #1 peak hour (`\$39,699.51`, `113` tx); **Afternoon (12:00–16:59)** handles `45.4%` of daily transactions (`\$148,023.34`).

---

## 4. Actionable Business Recommendations

1. **Grow Basket Size via Multi-Unit Bundles:** `Quantity` correlates more strongly with `Total` (`r = 0.71`) than `Unit price` (`r = 0.63`). Multi-item promotions can raise units per invoice without raising prices.
2. **Lift Underperforming Health & Beauty Category:** Bundle personal-care items with top-selling *Food and beverages* or *Fashion accessories*, and tailor men's grooming displays given high male spend in *Health and beauty*.
3. **Improve Branch B (Mandalay) Satisfaction:** Investigate checkout wait times, product availability, and customer service in Mandalay (`6.82` avg rating) to match Naypyitaw (`7.07`) and Yangon (`7.03`).
4. **Strengthen Member Loyalty Incentives:** Because Members do not currently outspend Normal customers meaningfully (`p = 0.537`), introduce member-exclusive discounts or points tiers to drive repeat larger baskets.
5. **Align Staffing & Promotions to Weekly/Hourly Peaks:** Add checkout capacity on **Saturdays** and during **18:00–20:00** evenings, and introduce **Monday** promotional offers to lift early-week traffic.

---

## 5. Dataset Limitations

- **Q1-only window (89 days):** Cannot measure full-year or holiday seasonality.
- **No unique Customer IDs:** Repeat customer behavior and retention rates cannot be tracked.
- **Fixed 4.7619% gross margin:** Margin differences across product lines cannot be evaluated.
- **Broad product lines only:** SKU-level pricing and inventory insights are unavailable.
