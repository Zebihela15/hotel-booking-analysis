-- PROJECT: Hotel Booking Analysis
-- FILE: analysis.sql
-- DESCRIPTION: 8 business questions analyzed via SQL



-- Tong quan KPI
SELECT
    COUNT(*)                                     AS total_bookings,
    SUM(CASE WHEN is_canceled = 0 THEN 1 ELSE 0 END) AS completed_bookings,
    SUM(CASE WHEN is_canceled = 1 THEN 1 ELSE 0 END) AS cancelled_bookings,
    ROUND(AVG(is_canceled) * 100, 2)             AS cancellation_rate_pct,
    ROUND(SUM(revenue), 2)                       AS total_revenue,
    ROUND(AVG(adr), 2)                           AS avg_daily_rate,
    ROUND(AVG(total_nights), 2)                  AS avg_nights_stay
FROM bookings;



-- Revenue theo thang (xu huong theo thoi gian)
SELECT
    arrival_year,
    arrival_month,
    arrival_month_name,
    COUNT(*)                          AS total_bookings,
    SUM(CASE WHEN is_canceled = 0 THEN 1 ELSE 0 END) AS completed,
    ROUND(SUM(revenue), 2)            AS total_revenue
FROM bookings
GROUP BY arrival_year, arrival_month, arrival_month_name
ORDER BY arrival_year, arrival_month;


--  So sanh 2 loai khach san (City vs Resort)
SELECT
    hotel,
    COUNT(*)                                          AS total_bookings,
    ROUND(AVG(is_canceled) * 100, 2)                  AS cancellation_rate_pct,
    ROUND(AVG(adr), 2)                                AS avg_adr,
    ROUND(AVG(total_nights), 2)                       AS avg_nights,
    ROUND(SUM(revenue), 2)                            AS total_revenue,
    ROUND(SUM(revenue) / COUNT(*), 2)                 AS revenue_per_booking
FROM bookings
GROUP BY hotel
ORDER BY total_revenue DESC;



--  Cancellation rate theo lead time 
SELECT
    lead_time_group,
    COUNT(*)                                          AS total_bookings,
    SUM(is_canceled)                                  AS cancelled,
    ROUND(AVG(is_canceled) * 100, 2)                  AS cancellation_rate_pct
FROM bookings
GROUP BY lead_time_group
ORDER BY
    CASE lead_time_group
        WHEN '0-7 days'   THEN 1
        WHEN '8-30 days'  THEN 2
        WHEN '31-90 days' THEN 3
        WHEN '90+ days'   THEN 4
    END;


--  Market segment (kenh dat phong) hieu qua

SELECT
    market_segment,
    COUNT(*)                                          AS total_bookings,
    ROUND(AVG(is_canceled) * 100, 2)                  AS cancellation_rate_pct,
    ROUND(SUM(revenue), 2)                            AS total_revenue,
    ROUND(AVG(adr), 2)                                AS avg_adr
FROM bookings
GROUP BY market_segment
ORDER BY total_revenue DESC;



--  Top 10 quoc gia khach den nhieu nhat

SELECT
    country,
    COUNT(*)                                          AS total_bookings,
    ROUND(AVG(is_canceled) * 100, 2)                  AS cancellation_rate_pct,
    ROUND(SUM(revenue), 2)                            AS total_revenue
FROM bookings
WHERE country != 'Unknown'
GROUP BY country
ORDER BY total_bookings DESC
LIMIT 10;



-- Khach quay lai (repeated guest) co gia tri hon khong?

SELECT
    CASE WHEN is_repeated_guest = 1 THEN 'Returning' ELSE 'New' END AS guest_type,
    COUNT(*)                                          AS total_bookings,
    ROUND(AVG(is_canceled) * 100, 2)                  AS cancellation_rate_pct,
    ROUND(AVG(adr), 2)                                AS avg_adr,
    ROUND(AVG(total_nights), 2)                       AS avg_nights,
    ROUND(SUM(revenue) / COUNT(*), 2)                 AS revenue_per_booking
FROM bookings
GROUP BY is_repeated_guest;


-- Q8: Deposit type co giam ty le huy khong?
SELECT
    deposit_type,
    COUNT(*)                                          AS total_bookings,
    SUM(is_canceled)                                  AS cancelled,
    ROUND(AVG(is_canceled) * 100, 2)                  AS cancellation_rate_pct
FROM bookings
GROUP BY deposit_type
ORDER BY total_bookings DESC;