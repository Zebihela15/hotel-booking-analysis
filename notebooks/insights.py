# Business insights va recommendations

import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

# Setup
conn = sqlite3.connect("data/hotel_bookings.db")

# Cau hinh chart dep
plt.rcParams['font.size'] = 11
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.titleweight'] = 'bold'

print("  HOTEL BOOKING ANALYSIS - BUSINESS INSIGHTS")

# INSIGHT 1: Lead Time vs Cancellation
print("\n[INSIGHT 1] LEAD TIME vs CANCELLATION RATE")

q1 = """
    SELECT lead_time_group,
           COUNT(*) AS bookings,
           ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate
    FROM bookings
    GROUP BY lead_time_group
    ORDER BY
        CASE lead_time_group
            WHEN '0-7 days' THEN 1
            WHEN '8-30 days' THEN 2
            WHEN '31-90 days' THEN 3
            WHEN '90+ days' THEN 4
        END
"""
df1 = pd.read_sql_query(q1, conn)
print(df1.to_string(index=False))

# Ve chart
fig, ax = plt.subplots(figsize=(9, 5))
colors = ['#2ECC71', '#F39C12', '#E67E22', '#E74C3C']  
bars = ax.bar(df1['lead_time_group'], df1['cancel_rate'], color=colors)

# Them so % len dau bar
for bar, rate in zip(bars, df1['cancel_rate']):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
            f"{rate}%", ha='center', fontweight='bold')

ax.set_title('Cancellation Rate Increases with Lead Time')
ax.set_xlabel('Lead Time Group')
ax.set_ylabel('Cancellation Rate (%)')
ax.set_ylim(0, 45)
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('charts/insight1_lead_time.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart saved: charts/insight1_lead_time.png")

print("""
FINDING:
  Khach dat truoc 90+ ngay co ty le huy 36.94% - GAP 4 LAN nhom 0-7 ngay (8.51%).

ROOT CAUSE:
  Khach dat som thuong giu cho khi ke hoach chua chac chan.
  Lead time cang dai -> kha nang thay doi ke hoach cang cao.

RECOMMENDATION:
  Ap dung deposit khong hoan lai cho booking > 90 ngay.
  Du kien giam cancellation tu 36.94% xuong ~25%, tang ~10% revenue tu nhom nay.
""")

# INSIGHT 2: Returning Guests - Loyalty Goldmine
print("\n[INSIGHT 2] NEW vs RETURNING GUESTS")

q2 = """
    SELECT
        CASE WHEN is_repeated_guest = 1 THEN 'Returning' ELSE 'New' END AS guest_type,
        COUNT(*) AS bookings,
        ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate,
        ROUND(AVG(adr), 2) AS avg_adr
    FROM bookings
    GROUP BY is_repeated_guest
"""
df2 = pd.read_sql_query(q2, conn)
print(df2.to_string(index=False))

# Tinh ty le returning
total = df2['bookings'].sum()
returning_pct = df2[df2['guest_type']=='Returning']['bookings'].iloc[0] / total * 100

# Ve chart so sanh
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Chart 1: Cancellation rate
axes[0].bar(df2['guest_type'], df2['cancel_rate'],
            color=['#3498DB', '#27AE60'])
axes[0].set_title('Cancellation Rate by Guest Type')
axes[0].set_ylabel('Cancellation Rate (%)')
for i, val in enumerate(df2['cancel_rate']):
    axes[0].text(i, val + 0.5, f"{val}%", ha='center', fontweight='bold')

# Chart 2: Pie cua share
axes[1].pie(df2['bookings'], labels=df2['guest_type'],
            autopct='%1.1f%%', colors=['#3498DB', '#27AE60'],
            startangle=90)
axes[1].set_title('Share of Total Bookings')

plt.tight_layout()
plt.savefig('charts/insight2_guest_type.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart saved: charts/insight2_guest_type.png")

print(f"""
FINDING:
  Returning guests chi chiem {returning_pct:.1f}% tong booking
  nhung co cancellation rate chi 8.24% (so voi 28.42% cua khach moi).

ROOT CAUSE:
  Khach quay lai da co trai nghiem tot, ho dat chac chan hon.
  Khach moi de bi dao dong, so sanh nhieu khach san.

RECOMMENDATION:
  1. Dau tu loyalty program de tang ty le returning tu {returning_pct:.1f}% len 8-10%.
  2. Returning guest = "stable revenue base" - du bao on dinh hon.
  3. Voi khach moi: gui email reminder + uu dai pre-arrival de giam huy.
""")

# INSIGHT 3: City Hotel vs Resort Hotel - Behavioral Difference
print("\n[INSIGHT 3] CITY HOTEL vs RESORT HOTEL")

q3 = """
    SELECT hotel,
           COUNT(*) AS bookings,
           ROUND(AVG(is_canceled) * 100, 2) AS cancel_rate,
           ROUND(AVG(adr), 2) AS avg_adr,
           ROUND(AVG(lead_time), 1) AS avg_lead_time,
           ROUND(SUM(revenue), 0) AS total_revenue
    FROM bookings
    GROUP BY hotel
"""
df3 = pd.read_sql_query(q3, conn)
print(df3.to_string(index=False))

# Ve chart so sanh 4 chi tieu
fig, axes = plt.subplots(2, 2, figsize=(11, 8))
metrics = [
    ('cancel_rate', 'Cancellation Rate (%)', '%'),
    ('avg_adr', 'Average Daily Rate ($)', '$'),
    ('avg_lead_time', 'Avg Lead Time (days)', 'd'),
    ('total_revenue', 'Total Revenue ($M)', 'M')
]

for ax, (col, title, unit) in zip(axes.flat, metrics):
    values = df3[col].values
    if col == 'total_revenue':
        values = values / 1_000_000  # convert sang trieu

    bars = ax.bar(df3['hotel'], values, color=['#E74C3C', '#16A085'])
    ax.set_title(title)
    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                f"{val:.1f}{unit}", ha='center', va='bottom', fontweight='bold')

plt.suptitle('City Hotel vs Resort Hotel: Side-by-Side Comparison',
             fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('charts/insight3_hotel_compare.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart saved: charts/insight3_hotel_compare.png")

print("""
FINDING:
  - City Hotel: cancel 30.21%, ADR $111, revenue $12.1M
  - Resort Hotel: cancel 23.71%, ADR $100, revenue $10.8M
  City Hotel huy nhieu hon nhung kiem revenue cao hon.

ROOT CAUSE:
  City Hotel phuc vu khach cong tac -> ke hoach cong viec hay thay doi.
  Resort Hotel phuc vu khach nghi duong -> ke hoach co dinh, da boook la di.

RECOMMENDATION:
  - City Hotel: ap dung "flexible cancellation" co tinh phi (vd huy 24h truoc check-in mat 50%).
  - Resort Hotel: tap trung tang ADR vao peak season (he, le).
  - Phan biet 2 chien luoc - khong dung chung policy cho ca 2 hotel.
""")

# INSIGHT 4: Peak Season Analysis
print("\n[INSIGHT 4] PEAK SEASON")

q4 = """
    SELECT arrival_month,
           arrival_month_name,
           ROUND(AVG(adr), 2) AS avg_adr,
           COUNT(*) AS bookings,
           ROUND(SUM(revenue), 0) AS revenue
    FROM bookings
    GROUP BY arrival_month, arrival_month_name
    ORDER BY arrival_month
"""
df4 = pd.read_sql_query(q4, conn)
print(df4.to_string(index=False))

# Ve combo chart: bar (bookings) + line (ADR)
fig, ax1 = plt.subplots(figsize=(11, 5))

# Bar - bookings
ax1.bar(df4['arrival_month_name'], df4['bookings'],
        color='#3498DB', alpha=0.7, label='Bookings')
ax1.set_xlabel('Month')
ax1.set_ylabel('Number of Bookings', color='#3498DB')
ax1.tick_params(axis='y', labelcolor='#3498DB')

# Line - ADR
ax2 = ax1.twinx()
ax2.plot(df4['arrival_month_name'], df4['avg_adr'],
         color='#E74C3C', marker='o', linewidth=2, label='Avg ADR')
ax2.set_ylabel('Average Daily Rate ($)', color='#E74C3C')
ax2.tick_params(axis='y', labelcolor='#E74C3C')

plt.title('Peak Season: Bookings & Daily Rate by Month')
plt.tight_layout()
plt.savefig('charts/insight4_peak_season.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart saved: charts/insight4_peak_season.png")

# Tim peak month
peak_month = df4.loc[df4['avg_adr'].idxmax()]
low_month = df4.loc[df4['avg_adr'].idxmin()]

print(f"""
FINDING:
  - Peak month: {peak_month['arrival_month_name']} (ADR ${peak_month['avg_adr']})
  - Low month: {low_month['arrival_month_name']} (ADR ${low_month['avg_adr']})
  - Chenh lech ADR ~{((peak_month['avg_adr']/low_month['avg_adr'])-1)*100:.0f}%

ROOT CAUSE:
  He la mua du lich chinh, demand cao -> giay phong tang.
  Mua dong it khach -> giam gia de kich cau.

RECOMMENDATION:
  1. Dynamic pricing: tang gia 15-20% vao thang {peak_month['arrival_month_name']}-{peak_month['arrival_month_name']}.
  2. Off-peak: tung goi combo (phong + an + spa) de tang revenue.
  3. Forecast nhan su va inventory dua theo peak season.
""")

# INSIGHT 5: TWIST - Revenue per Customer (VIP Analysis)
print("\n[INSIGHT 5] VIP CUSTOMERS - REVENUE CONCENTRATION")

# Phan tich: bao nhieu % khach hang dem lai 80% revenue?
q5 = """
    SELECT market_segment,
           COUNT(*) AS bookings,
           ROUND(AVG(adr), 2) AS avg_adr,
           ROUND(AVG(total_nights), 2) AS avg_nights,
           ROUND(SUM(revenue), 0) AS total_revenue
    FROM bookings
    WHERE is_canceled = 0
    GROUP BY market_segment
    ORDER BY total_revenue DESC
"""
df5 = pd.read_sql_query(q5, conn)
print(df5.to_string(index=False))

# Tinh % cumulative cua revenue (Pareto)
df5_sorted = df5.sort_values('total_revenue', ascending=False).reset_index(drop=True)
df5_sorted['cum_revenue_pct'] = (df5_sorted['total_revenue'].cumsum() /
                                  df5_sorted['total_revenue'].sum() * 100).round(1)
print("\nPareto - % cumulative revenue theo segment:")
print(df5_sorted[['market_segment', 'total_revenue', 'cum_revenue_pct']].to_string(index=False))

# Ve Pareto chart
fig, ax1 = plt.subplots(figsize=(11, 5))

bars = ax1.bar(df5_sorted['market_segment'],
               df5_sorted['total_revenue']/1_000_000,
               color='#2980B9', alpha=0.8)
ax1.set_xlabel('Market Segment')
ax1.set_ylabel('Revenue ($M)', color='#2980B9')
ax1.tick_params(axis='x', rotation=30)

ax2 = ax1.twinx()
ax2.plot(df5_sorted['market_segment'], df5_sorted['cum_revenue_pct'],
         color='#E67E22', marker='o', linewidth=2)
ax2.axhline(y=80, color='red', linestyle='--', alpha=0.5, label='80% threshold')
ax2.set_ylabel('Cumulative Revenue %', color='#E67E22')
ax2.set_ylim(0, 110)
ax2.legend(loc='center right')

plt.title('Pareto: Which Channels Drive 80% of Revenue?')
plt.tight_layout()
plt.savefig('charts/insight5_pareto.png', dpi=150, bbox_inches='tight')
plt.close()
print("\nChart saved: charts/insight5_pareto.png")

# Tim top channels chiem 80%
top_channels = df5_sorted[df5_sorted['cum_revenue_pct'] <= 80]
print(f"""
FINDING (80/20 rule):
  Top {len(top_channels)+1} channels (out of {len(df5_sorted)}) chiem 80% revenue.
  -> Don luc vao nhung channel nay.

RECOMMENDATION:
  1. Tap trung marketing budget vao top channels.
  2. Voi channel cancellation cao (vd Online TA): ap dung non-refundable rate.
  3. Diversify nhe nhang sang channel cancel thap (Direct, Corporate).
""")

conn.close()
