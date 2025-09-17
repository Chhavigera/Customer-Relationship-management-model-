import sqlite3

conn = sqlite3.connect('customers.db')
cursor = conn.cursor()

# Insert dummy customer records
customers = [
    ("Alice", "alice@example.com", "1234567890"),
    ("Bob", "bob@example.com", "9876543210"),
    ("Charlie", "charlie@example.com", "1122334455"),
]

cursor.executemany("INSERT INTO customers (name, email, phone) VALUES (?, ?, ?);", customers)
conn.commit()
print("✅ Sample customers added!")

conn.close()
