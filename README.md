# Retail Sales Exploratory Data Analysis (EDA)

## 1. Project Overview
This project performs a complete, beginner-friendly **Exploratory Data Analysis (EDA)** on retail supermarket transaction data. Using Python, Pandas, NumPy, Matplotlib, and Seaborn inside a Jupyter Notebook, the analysis examines sales performance, customer purchasing behavior, product category trends, branch/city comparisons, payment preferences, customer satisfaction ratings, and time-based patterns.

---

## 2. Internship Task Information
- **Program:** CodeAlpha Data Analytics Internship
- **Task:** Task 2 — Exploratory Data Analysis (EDA)
- **Domain:** Retail / Supermarket Sales Analytics

---

## 3. Objectives
- Analyze sales and revenue patterns across 1,000 supermarket transactions.
- Identify the best- and worst-performing product categories.
- Compare city-wise and branch-wise sales and rating performance.
- Evaluate customer purchasing behavior across customer types (Member vs. Normal) and gender.
- Identify payment method preferences across branches.
- Analyze customer satisfaction ratings and test relationships using statistical hypothesis tests.
- Uncover daily, weekly, and hourly shopping trends and translate findings into actionable business recommendations.

---

## 4. Dataset Information & Source
- **Dataset:** Supermarket Sales Dataset
- **Source URL:** https://raw.githubusercontent.com/selva86/datasets/master/supermarket_sales.csv
- **Local Raw Path:** `data/raw/supermarket_sales.csv`
- **Local Cleaned Path:** `data/processed/cleaned_sales.csv`
- **Size:** 1,000 rows × 17 original columns (21 columns after cleaning and temporal feature extraction)
- **Time Period:** January 1, 2019 – March 30, 2019 (Q1 2019)

| Column | Description |
| :--- | :--- |
| `Invoice ID` | Unique transaction identifier |
| `Branch` | Store branch code (`A`, `B`, `C`) |
| `City` | Store city (`Yangon`, `Mandalay`, `Naypyitaw`) |
| `Customer type` | `Member` (loyalty card) or `Normal` |
| `Gender` | Customer gender (`Female`, `Male`) |
| `Product line` | Product category (6 categories) |
| `Unit price` | Price per item (\$) |
| `Quantity` | Number of units purchased (1–10) |
| `Tax 5%` | 5% tax amount (\$) |
| `Total` | Total invoice amount including tax (\$) |
| `Date` | Transaction date (`MM/DD/YYYY` in raw, `YYYY-MM-DD` in cleaned) |
| `Time` | Transaction time (`HH:MM`) |
| `Payment` | Payment method (`Ewallet`, `Cash`, `Credit card`) |
| `cogs` | Cost of goods sold (\$) |
| `gross margin percentage` | Constant gross margin percentage (`4.7619%`) |
| `gross income` | Gross income earned (\$) |
| `Rating` | Customer satisfaction rating (`4.0` to `10.0`) |

---

## 5. Technologies Used
- **Python** (tested on Python 3.14; compatible with Python 3.13+)
- **Pandas** — Data loading, cleaning, grouping, and summary statistics
- **NumPy** — Numerical computations and statistical hypothesis testing
- **Matplotlib** — Core plotting and figure export
- **Seaborn** — Statistical data visualizations
- **Jupyter Notebook** — Interactive analysis and storytelling (run in **VS Code**)

---

## 6. Project Folder Structure

```text
CodeAlpha_EDA_Retail_Sales/
│
├── data/
│   ├── raw/
│   │   └── supermarket_sales.csv
│   └── processed/
│       └── cleaned_sales.csv
│
├── notebooks/
│   └── 01_retail_sales_eda.ipynb
│
├── outputs/
│   └── figures/
│       ├── 01_product_line_revenue.png
│       ├── 02_city_sales_comparison.png
│       ├── 03_payment_method_distribution.png
│       ├── 04_customer_type_distribution.png
│       ├── 05_gender_sales_analysis.png
│       ├── 06_daily_sales_trend.png
│       ├── 07_customer_rating_distribution.png
│       ├── 08_correlation_heatmap.png
│       └── 09_temporal_sales_patterns.png
│
├── reports/
│   └── EDA_Summary_Report.md
│
├── src/
│   ├── data_loading.py
│   └── data_cleaning.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 7. Installation Instructions

1. **Clone or download** this repository and open the `CodeAlpha_EDA_Retail_Sales` folder in **VS Code**.
2. **Create a virtual environment** in the project root:
   ```bash
   python -m venv .venv
   ```
3. **Activate the virtual environment:**
   - **Windows (PowerShell):**
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```
4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 8. How to Run the Notebook

### Option A: Directly in VS Code (Recommended for Beginners)
1. Open `notebooks/01_retail_sales_eda.ipynb` in VS Code.
2. Click **Select Kernel** (top right) and choose the `.venv` Python environment.
3. Click **Run All** to execute every cell from top to bottom.

### Option B: Via Terminal (Jupyter or `nbconvert`)
- Launch Jupyter Notebook in your browser:
  ```bash
  python -m jupyter notebook notebooks/01_retail_sales_eda.ipynb
  ```
- Or execute the entire notebook headlessly and update saved outputs:
  ```bash
  python -m nbconvert --to notebook --execute --inplace notebooks/01_retail_sales_eda.ipynb
  ```

---

## 9. Analysis Performed
- **Section A (Introduction):** Purpose of EDA, dataset background, business problem, and 8 research questions.
- **Section B (Data Loading):** Safe CSV loading via `src/data_loading.py`, inspecting head/tail, shape, columns, and data types.
- **Section C (Data Cleaning):** Verified 0 missing values, 0 duplicates, consistent categorical labels, exact arithmetic checks, IQR outlier inspection (retaining 9 valid high-value transactions), `Date` conversion, temporal feature extraction, and saving `data/processed/cleaned_sales.csv`.
- **Section D (Descriptive Statistics):** Mean, median, mode, standard deviation, min/max for numeric variables, and frequency distributions for categorical columns.
- **Section E (Exploratory Analysis & Hypothesis Testing):** Answered all 8 business questions using `groupby()` aggregations, pivot tables, Welch's t-tests, 10,000-iteration permutation tests, Monte Carlo Chi-square independence tests, and Pearson correlation analysis.
- **Section F (Data Visualization):** Generated and exported 9 formatted charts to `outputs/figures/`.
- **Section G & H (Business Insights & Conclusion):** Summarized 8 actionable findings, overall recommendations, and dataset limitations (also captured in `reports/EDA_Summary_Report.md`).

---

## 10. Visualizations
All charts are saved in `outputs/figures/`:
1. `01_product_line_revenue.png` — Horizontal bar chart of total revenue across the 6 product lines.
2. `02_city_sales_comparison.png` — Side-by-side comparison of total revenue and average invoice value by city.
3. `03_payment_method_distribution.png` — Overall payment method counts and city-level breakdown.
4. `04_customer_type_distribution.png` — Transaction count and revenue comparison for Member vs. Normal shoppers.
5. `05_gender_sales_analysis.png` — Overall gender revenue split and product-line breakdown by gender.
6. `06_daily_sales_trend.png` — Daily revenue time series with a 7-day moving average.
7. `07_customer_rating_distribution.png` — Rating histogram with KDE/mean/median lines and city-wise boxplots.
8. `08_correlation_heatmap.png` — Pearson correlation matrix of numerical transaction features.
9. `09_temporal_sales_patterns.png` — Hourly revenue profile (10:00–20:00) and revenue by day of week.

---

## 11. Key Findings
- **Total Revenue:** **\$322,966.75** across 1,000 invoices (**5,510** units sold, **\$15,379.37** gross income).
- **Top Product Line:** **Food and beverages** led revenue (**\$56,144.84**) and average rating (**7.11**), while **Health and beauty** ranked lowest (**\$49,193.74**).
- **Top City & Branch:** **Branch C (Naypyitaw)** generated the highest revenue (**\$110,568.71**), highest average invoice (**\$337.10**), and highest satisfaction (**7.07**), while **Branch B (Mandalay)** had the lowest average rating (**6.82**).
- **Payment Preferences:** **Ewallet** (`345` tx) and **Cash** (`344` tx) were essentially tied in popularity, with **Cash** bringing the highest dollar volume (**\$112,206.57**).
- **Customer Segments:** **Members** (`\$164,223.44`) vs. **Normal** (`\$158,743.30`) showed no statistically significant difference in average spend (`p = 0.537`). **Female** (`\$167,882.92`) and **Male** (`\$155,083.82`) shoppers differed sharply by category: women spent more on *Food and beverages* and *Fashion accessories*, while men spent more on *Health and beauty*.
- **Customer Satisfaction:** Overall mean rating is **6.97 / 10.0** (median **7.00**), with near-zero correlation to invoice spend (`r = -0.04`).
- **Peak Shopping Windows:** **January** led monthly sales (**\$116,291.87**), **Saturday** led weekly sales (**\$56,120.81**), and **19:00 (7 PM)** was the peak hour (**\$39,699.51**).

---

## 12. Conclusion
This exploratory analysis demonstrates that supermarket revenue across Yangon, Mandalay, and Naypyitaw is driven more strongly by **basket quantity (`r = 0.71`)** than unit price (`r = 0.63`), peaks during **Saturday** and **19:00 evening hours**, and exhibits clear **gender-based category preferences**. Implementing multi-unit bundles, enhancing Member loyalty perks, targeting *Health and beauty* promotions, and addressing Branch B (Mandalay) service satisfaction provide immediate, data-backed opportunities for growth.
