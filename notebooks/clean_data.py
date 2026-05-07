# 02_clean_data.py
# Lam sach du lieu hotel booking

import pandas as pd
import numpy as np

# DOC DATA
df = pd.read_csv("data/hotel_bookings.csv")
print(f"Shape ban dau: {df.shape}")

# XU LY MISSING VALUES
print("\n--- XU LY MISSING ---")

# Drop cot 'company' vi missing 94.3%
df = df.drop(columns=["company"])
print("Da drop cot 'company'")

# Cot 'agent': missing nghia la khong qua agent -> dien 0
df["agent"] = df["agent"].fillna(0)
print("Da dien 'agent' = 0")

# Cot 'country': dien 'Unknown' de khong mat dong
df["country"] = df["country"].fillna("Unknown")
print("Da dien 'country' = Unknown")

# Cot 'children': dien 0 (gia su khong co tre em)
df["children"] = df["children"].fillna(0)
print("Da dien 'children' = 0")

# Kiem tra lai
print("\nMissing sau khi xu ly:")
print(df.isnull().sum().sum(), "(phai = 0)")


# XU LY LOI LOGIC (

# Xoa booking co 0 khach (vo ly)
before = len(df)
df["total_guests"] = df["adults"] + df["children"] + df["babies"]
df = df[df["total_guests"] > 0]
print(f"Da xoa {before - len(df)} dong co 0 khach")

# Xoa booking co ADR < 0 (gia phong am la sai)
before = len(df)
df = df[df["adr"] >= 0]
print(f"Da xoa {before - len(df)} dong co ADR am")

# Xoa outlier ADR cuc lon (> 1000 USD/dem la bat thuong)
before = len(df)
df = df[df["adr"] < 1000]
print(f"Da xoa {before - len(df)} dong ADR > 1000")

# Xoa duplicate
before = len(df)
df = df.drop_duplicates()
print(f"Da xoa {before - len(df)} dong duplicate")

#CHUYEN KIEU DU LIEU

print("\n--- CONVERT DATA TYPE ---")

# Convert children, agent ve int 
df["children"] = df["children"].astype(int)
df["agent"] = df["agent"].astype(int)

# Tao cot ngay check-in tu 3 cot rieng le
# Dataset co arrival_date_year, arrival_date_month (ten thang), arrival_date_day_of_month
df["arrival_date"] = pd.to_datetime(
    df["arrival_date_year"].astype(str) + "-" +
    df["arrival_date_month"] + "-" +
    df["arrival_date_day_of_month"].astype(str),
    format="%Y-%B-%d"
)
print("Da tao cot 'arrival_date'")

# Convert reservation_status_date
df["reservation_status_date"] = pd.to_datetime(df["reservation_status_date"])

# PHAN 5: TAO COT MOI (FEATURE ENGINEERING)



# Tong so dem o
df["total_nights"] = df["stays_in_weekend_nights"] + df["stays_in_week_nights"]

# Revenue (chi tinh cho booking khong huy)
# Revenue = ADR x so dem
df["revenue"] = df.apply(
    lambda x: x["adr"] * x["total_nights"] if x["is_canceled"] == 0 else 0,
    axis=1
)

# Phan loai khach: gia dinh hay khong
df["is_family"] = ((df["children"] > 0) | (df["babies"] > 0)).astype(int)

# Phan loai lead time (cho insight ve cancellation)
def lead_time_group(days):
    if days <= 7:
        return "0-7 days"
    elif days <= 30:
        return "8-30 days"
    elif days <= 90:
        return "31-90 days"
    else:
        return "90+ days"

df["lead_time_group"] = df["lead_time"].apply(lead_time_group)

# Tach nam, thang, mua tu arrival_date
df["arrival_year"] = df["arrival_date"].dt.year
df["arrival_month"] = df["arrival_date"].dt.month
df["arrival_month_name"] = df["arrival_date"].dt.strftime("%b")

# Xac dinh mua (Q1, Q2, Q3, Q4)
df["arrival_quarter"] = df["arrival_date"].dt.quarter

# Xoa booking co total_nights = 0 (chi book ma khong o, khong co y nghia)
before = len(df)
df = df[df["total_nights"] > 0]
print(f"Da xoa {before - len(df)} dong co 0 dem o")

print("\nDa tao xong cac cot moi:")
print("- total_nights, revenue, is_family")
print("- lead_time_group, arrival_year/month/quarter")


# LUU FILE


print(f"Shape cuoi cung: {df.shape}")

df.to_csv("data/hotel_bookings_clean.csv", index=False)
print("Da luu: data/hotel_bookings_clean.csv")

# Xem qua data sach
print("\n--- 5 DONG DAU SAU CLEANING ---")
print(df[["hotel", "is_canceled", "lead_time", "arrival_date",
         "total_nights", "adr", "revenue", "lead_time_group"]].head())

print("\n--- THONG KE NHANH ---")
print(f"Tong booking: {len(df):,}")
print(f"Booking khong huy: {(df['is_canceled']==0).sum():,}")
print(f"Booking huy: {(df['is_canceled']==1).sum():,}")
print(f"Ty le huy: {df['is_canceled'].mean()*100:.1f}%")
print(f"Tong revenue: ${df['revenue'].sum():,.0f}")