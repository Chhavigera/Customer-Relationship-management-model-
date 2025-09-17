import sqlite3

conn = sqlite3.connect('customers.db')
c = conn.cursor()

# Replace with your actual username
username = 'your_username'

c.execute("UPDATE users SET role = 'admin' WHERE username = ?", (username,))
conn.commit()
conn.close()

print(f"{username} is now an admin ✅")
