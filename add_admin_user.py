import sqlite3

conn = sqlite3.connect('customers.db')
c = conn.cursor()

username = 'admin'
password = 'admin123'
role = 'admin'

try:
    c.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", (username, password, role))
    conn.commit()
    print(f"✅ Admin user created: {username} / {password}")
except sqlite3.IntegrityError:
    print("⚠️ Admin user already exists.")

conn.close()
