import pandas as pd

# doc file CSV
df = pd.read_csv("data/hotel_bookings.csv")

# 1. Xem kich thuoc dataset

print("KICH THUOC DATASET")
print("=" * 50)
print(f"So dong: {df.shape[0]}")
print(f"So cot: {df.shape[1]}")

# 2. Xem ten cac cot
print("\n" + "=" * 50)
print("DANH SACH COT")
print(df.columns.tolist())

# 3. Xem 5 dong dau
print("\n" + "=" * 50)
print("5 DONG DAU TIEN")
print(df.head())

# 4. Xem kieu du lieu
print("\n" + "=" * 50)
print("KIEU DU LIEU")
print(df.dtypes)

# 5. Xem missing values
print("\n" + "=" * 50)
print("MISSING VALUES")
missing = df.isnull().sum()
missing = missing[missing > 0].sort_values(ascending=False)
print(missing)

# 6. Thong ke nhanh cot so
print("\n" + "=" * 50)
print("THONG KE COT SO")
print(df.describe())

# 7. Xem cac gia tri unique cua mot so cot quan trong
print("\n" + "=" * 50)
print("GIA TRI UNIQUE CAC COT QUAN TRONG")
print(f"hotel: {df['hotel'].unique()}")
print(f"meal: {df['meal'].unique()}")
print(f"market_segment: {df['market_segment'].unique()}")
print(f"deposit_type: {df['deposit_type'].unique()}")
print(f"reservation_status: {df['reservation_status'].unique()}")