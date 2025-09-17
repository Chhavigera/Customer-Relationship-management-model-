import sqlite3

conn = sqlite3.connect('customers.db')
c = conn.cursor()

username = 'amit'  # change this to what you saw in the dashboard

c.execute("SELECT username, role FROM users WHERE username = ?", (username,))
user = c.fetchone()
conn.close()

if user:
    print(f"Username: {user[0]}, Role: {user[1]}")
else:
    print("User not found.")
