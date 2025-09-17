import sqlite3

conn = sqlite3.connect('customers.db')
c = conn.cursor()

c.execute("SELECT username, role FROM users")
users = c.fetchall()

print("🔎 All users in your database:\n")
for user in users:
    print(f"- Username: {user[0]}, Role: {user[1]}")

conn.close()
