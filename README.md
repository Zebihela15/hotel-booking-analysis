# Hotel Booking Analysis

Built a business-focused hotel booking analytics solution to reduce cancellations and improve revenue decisions through data storytelling and interactive dashboards.

![Dashboard Preview](charts/dashboard_preview.png)

---

## Project Overview

This project analyzes booking data from two hotels in Portugal (City Hotel & Resort Hotel) covering 2015–2017. The goal is to identify **actionable business insights** that can help reduce cancellation rates and increase revenue.

**Dataset source:** [Hotel Booking Demand Dataset – Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)

---

## Tools & Technologies

| Tool | Purpose |
|------|---------|
| **Python (Pandas)** | Data cleaning, feature engineering, visualization |
| **SQL (SQLite)** | Business querying & aggregations |
| **Power BI** | Interactive dashboard with story-driven layout |
| **Git/GitHub** | Version control & portfolio |

---

## Key Findings

### 1. Lead Time Strongly Predicts Cancellation
Bookings made **90+ days in advance** have a **37% cancellation rate** — over **4x higher** than bookings made within 7 days (8.5%).

> **Recommendation:** Implement non-refundable deposit for bookings >90 days ahead. Estimated cancellation reduction: 8-10 percentage points.

### 2. Returning Guests = Untapped Goldmine
Returning guests represent only **3.6% of bookings** but cancel **3.4x less** than new guests (8% vs 28%).

> **Recommendation:** Invest in loyalty program to grow returning guest base from 3.6% to 8-10%, creating a stable revenue baseline.

### 3. City Hotel vs Resort Hotel Need Different Strategies
- **City Hotel:** 30% cancellation, $111 ADR — business travelers with flexible plans
- **Resort Hotel:** 24% cancellation, $100 ADR — leisure travelers with fixed plans

> **Recommendation:** Apply stricter cancellation policy for City Hotel; focus on dynamic pricing during peak season for Resort.

### 4. Strong Seasonality
Summer months (Jul–Aug) show 30-40% higher ADR than winter months.

> **Recommendation:** Implement dynamic pricing — increase rates 15-20% during peak; offer combo packages off-peak.

### 5. 80/20 Pareto Rule
Top 2-3 market segments generate **80% of revenue** (Online TA, Offline TA/TO, Direct).

> **Recommendation:** Concentrate marketing budget on top channels; reduce dependency on high-cancellation OTA channels.

---

## Project Structure

```
hotel-booking-analysis/
│
├── data/                    # Data files (not tracked - see Setup)
│
├── notebooks/               # Python scripts
│   ├── 01_explore_data.py   # Initial data exploration
│   ├── 02_clean_data.py     # Data cleaning & feature engineering
│   ├── 03_load_to_sql.py    # Load clean data into SQLite
│   ├── 04_run_sql.py        # Execute SQL business queries
│   └── 05_insights.py       # Generate insights & charts
│
├── sql/
│   └── analysis.sql         # 8 business questions in SQL
│
├── dashboard/
│   └── hotel_dashboard.pbix # Power BI dashboard
│
├── charts/                  # Generated visualizations
│   ├── insight1_lead_time.png
│   ├── insight2_guest_type.png
│   ├── insight3_hotel_compare.png
│   ├── insight4_peak_season.png
│   ├── insight5_pareto.png
│   └── dashboard_preview.png
│
├── requirements.txt         # Python dependencies
├── .gitignore
└── README.md
```

---

## How to Reproduce

### 1. Clone repository
```bash
git clone https://github.com/YOUR_USERNAME/hotel-booking-analysis.git
cd hotel-booking-analysis
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Download dataset
Download `hotel_bookings.csv` from [Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand) and place it in the `data/` folder.

### 4. Run pipeline
```bash
python notebooks/01_explore_data.py
python notebooks/02_clean_data.py
python notebooks/03_load_to_sql.py
python notebooks/04_run_sql.py
python notebooks/05_insights.py
```

### 5. Open dashboard
Open `dashboard/hotel_dashboard.pbix` in Power BI Desktop.

---

## Dashboard Story Flow

The dashboard follows a **WHAT → WHEN → WHY → WHO → ACTION** narrative:

1. **WHAT** — KPI cards show overall performance ($23M revenue, 27.7% cancellation)
2. **WHEN** — Line chart reveals seasonal revenue patterns
3. **WHY** — Lead time bar chart explains cancellation root cause
4. **WHO** — Top 10 countries identify customer geography
5. **ACTION** — Market segment analysis guides resource allocation

---

## Skills Demonstrated

- **Data Cleaning:** Handled 119K rows with missing values, logical errors, duplicates
- **Feature Engineering:** Created `total_nights`, `revenue`, `lead_time_group`, `is_family`
- **SQL:** Window functions, conditional aggregation, CASE WHEN, custom sorting
- **DAX:** Measures with CALCULATE, DIVIDE, FILTER context
- **Data Storytelling:** Story-flow dashboard with actionable recommendations

---
