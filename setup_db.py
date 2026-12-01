import sqlite3

conn = sqlite3.connect("database.db")
conn.execute("CREATE TABLE IF NOT EXISTS produk (id INTEGER PRIMARY KEY, nama TEXT, Harga INTEGER, stok INTEGER)")
conn.executemany(
    "INSERT INTO produk (nama, harga, stok) VALUES (?, ?, ?)",
    [("Kopi Arabika", 45000, 20), ("Matcha", 30000, 35), ("Gula Aren", 25000, 0)],
)
conn.commit()
conn.close()
print("Database.db siap digunakan")