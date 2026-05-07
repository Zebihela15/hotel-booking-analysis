# Load data sach vao SQLite database

import pandas as pd
import sqlite3

# Doc data sach
df = pd.read_csv("data/hotel_bookings_clean.csv")
print(f"Shape: {df.shape}")

# 2. Ket noi/tao database 
conn = sqlite3.connect("data/hotel_bookings.db")
print("Da ket noi database")

# 3. Day DataFrame vao SQL
# if_exists='replace': neu bang da ton tai thi ghi de
df.to_sql("bookings", conn, if_exists="replace", index=False)
print("Da load data vao bang 'bookings'")

# 4. Kiem tra: dem so dong
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM bookings")
count = cursor.fetchone()[0]
print(f"Tong so dong trong DB: {count}")

# 5. Xem cau truc bang
cursor.execute("PRAGMA table_info(bookings)")
columns = cursor.fetchall()
print(f"\nSo cot: {len(columns)}")
print("Mot so cot quan trong:")
for col in columns[:10]:
    print(f"  {col[1]} ({col[2]})")

# 6. Dong ket noi
conn.close()
print("\nDone!")