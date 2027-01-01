import csv
import sqlite3
# This script reads data from a CSV file and loads it into an SQLite database.
csv_path = r"house-prices-advanced-regression-techniques\train.csv"
db_path = "housing.db"

# Connect to SQLite (creates housing.db if it doesn't exist)
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create table matching the exact columns from your Pandas script
cursor.execute("DROP TABLE IF EXISTS houses;")
cursor.execute("""
    CREATE TABLE houses (
        Id INTEGER PRIMARY KEY,
        LotArea INTEGER,
        YearBuilt INTEGER,
        FirstFlrSF INTEGER,
        SecondFlrSF INTEGER,
        FullBath INTEGER,
        BedroomAbvGr INTEGER,
        TotRmsAbvGrd INTEGER,
        SalePrice INTEGER
    );
""")

# Read CSV and insert rows into SQLite
with open(csv_path, mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    rows_to_insert = []
    
    for row in reader:
        rows_to_insert.append((
            int(row["Id"]),
            int(row["LotArea"]),
            int(row["YearBuilt"]),
            int(row["1stFlrSF"]),
            int(row["2ndFlrSF"]),
            int(row["FullBath"]),
            int(row["BedroomAbvGr"]),
            int(row["TotRmsAbvGrd"]),
            int(row["SalePrice"])
        ))

cursor.executemany("""INSERT INTO houses VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);""", rows_to_insert)

conn.commit()
conn.close()
print(f"Successfully loaded {len(rows_to_insert)} rows into {db_path}.")
