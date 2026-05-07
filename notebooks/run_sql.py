import sqlite3
import pandas as pd

# Ket noi DB
conn = sqlite3.connect("data/hotel_bookings.db")

# Helper function: chay query va print ket qua
def run_query(title, query):
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)
    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))
    return result

# Tong quan KPI
run_query("Q1: TONG QUAN KPI", """
    SELECT
        COUNT(*) AS total_bookings,
        SUM(CASE WHEN is_canceled = 0 THEN 1 ELSE 0 END) AS completed,
        SUM(CASE WHEN is_canceled = 1 THEN 1 ELSE 0 END) AS cancelled,
        ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
        ROUND(SUM(revenue), 2) AS total_revenue,
        ROUND(AVG(adr), 2) AS avg_adr
    FROM bookings;
""")

# Revenue theo thang
run_query("Q2: REVENUE THEO THANG", """
    SELECT
        arrival_year,
        arrival_month,
        arrival_month_name,
        COUNT(*) AS bookings,
        ROUND(SUM(revenue), 2) AS revenue
    FROM bookings
    GROUP BY arrival_year, arrival_month, arrival_month_name
    ORDER BY arrival_year, arrival_month
    LIMIT 12;
""")

# City vs Resort Hotel
run_query("Q3: CITY vs RESORT HOTEL", """
    SELECT
        hotel,
        COUNT(*) AS bookings,
        ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
        ROUND(AVG(adr), 2) AS avg_adr,
        ROUND(SUM(revenue), 2) AS total_revenue
    FROM bookings
    GROUP BY hotel
    ORDER BY total_revenue DESC;
""")

# Lead time vs Cancellation
run_query("Q4: LEAD TIME vs CANCELLATION (KEY INSIGHT)", """
    SELECT
        lead_time_group,
        COUNT(*) AS bookings,
        SUM(is_canceled) AS cancelled,
        ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct
    FROM bookings
    GROUP BY lead_time_group
    ORDER BY
        CASE lead_time_group
            WHEN '0-7 days' THEN 1
            WHEN '8-30 days' THEN 2
            WHEN '31-90 days' THEN 3
            WHEN '90+ days' THEN 4
        END;
""")

# Market segment
run_query("Q5: MARKET SEGMENT", """
    SELECT
        market_segment,
        COUNT(*) AS bookings,
        ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
        ROUND(SUM(revenue), 2) AS total_revenue
    FROM bookings
    GROUP BY market_segment
    ORDER BY total_revenue DESC;
""")

# Top 10 Countries
run_query("Q6: TOP 10 COUNTRIES", """
    SELECT
        country,
        COUNT(*) AS bookings,
        ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
        ROUND(SUM(revenue), 2) AS total_revenue
    FROM bookings
    WHERE country != 'Unknown'
    GROUP BY country
    ORDER BY bookings DESC
    LIMIT 10;
""")

# New vs Returning Guest
run_query("Q7: NEW vs RETURNING GUEST", """
    SELECT
        CASE WHEN is_repeated_guest = 1 THEN 'Returning' ELSE 'New' END AS guest_type,
        COUNT(*) AS bookings,
        ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct,
        ROUND(AVG(adr), 2) AS avg_adr,
        ROUND(SUM(revenue) / COUNT(*), 2) AS revenue_per_booking
    FROM bookings
    GROUP BY is_repeated_guest;
""")

# Deposit type
run_query("Q8: DEPOSIT TYPE", """
    SELECT
        deposit_type,
        COUNT(*) AS bookings,
        ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate_pct
    FROM bookings
    GROUP BY deposit_type
    ORDER BY bookings DESC;
""")

conn.close()
print("\n" + "=" * 70)
print("DONE! Da chay xong 8 queries.")
print("=" * 70)