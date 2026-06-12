import sqlite3

# 1. THE EXTRACTION (Simulated)
# 3. THE EXTRACT / TRANSFORM (Simulated raw data)
# In the real world, you might scrape this or pull it from an API.
# Notice how messy this data is: inconsistent dates, dollar signs mixed with raw numbers, and missing values.
raw_sales_data = [
    {"item": "Royal Worcester Teacup", "platform": "eBay", "price": "$45.00", "date": "2026-05-10"},
    {"item": "Tirschenreuth Plate", "platform": "FB Marketplace", "price": "30", "date": "11-May-2026"},
    {"item": "Universal Potteries Jug", "platform": "eBay", "price": None, "date": "2026-05-12"},
    {"item": "Dean Koontz 1st Edition", "platform": "eBay", "price": "$120.50", "date": "2026-05-15"}
]
conn = sqlite3.connect('resale_market.db')
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_name TEXT,
        platform TEXT,
        raw_price TEXT,
        sale_date TEXT
    )
''')
for row in raw_sales_data:
    cursor.execute('''
        INSERT INTO sales (item_name, platform, raw_price, sale_date)
        VALUES (?, ?, ?, ?)
    ''', (row['item'], row['platform'], row['price'], row['date']))
conn.commit()
print("Data loaded successfully into resale_market.db!\n")
print("Current records in the database:")
cursor.execute('SELECT * FROM sales')
for record in cursor.fetchall():
    print(record)

 
conn.close()   

