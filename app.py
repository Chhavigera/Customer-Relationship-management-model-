from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Initialize database
def init_db():
    conn = sqlite3.connect('customers.db')
    c = conn.cursor()

    # Create users table
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')

    # Create customers table
    c.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

# Home route
@app.route('/')
def home():
    if 'username' in session:
        conn = sqlite3.connect('customers.db')
        c = conn.cursor()
        c.execute('SELECT * FROM customers')
        customers = c.fetchall()

        stats = {
            'total_customers': len(customers),
            'active_deals': 5,
            'total_revenue': 12000.0
        }

        conn.close()

        return render_template(
            'home.html',
            customers=customers,
            role=session['role'],
            stats=stats
        )
    else:
        return redirect('/login')

# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if not username or not password:
            return "Username or Password missing", 400

        conn = sqlite3.connect('customers.db')
        c = conn.cursor()
        c.execute('SELECT * FROM users WHERE username=? AND password=?', (username, password))
        user = c.fetchone()
        conn.close()

        if user:
            session['username'] = user[1]
            session['role'] = user[3]
            return redirect('/')
        else:
            return "Invalid credentials", 401

    return render_template('login.html')

# Signup
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        role = request.form.get('role')

        if not username or not password or not role:
            return "All fields are required", 400

        conn = sqlite3.connect('customers.db')
        c = conn.cursor()
        c.execute('INSERT INTO users (username, password, role) VALUES (?, ?, ?)', (username, password, role))
        conn.commit()
        conn.close()

        return redirect('/login')

    return render_template('signup.html')

# Add customer
@app.route('/customers', methods=['POST'])
def add_customer():
    if session.get('role') != 'admin':
        return 'Access denied', 403

    name = request.form.get('name')
    email = request.form.get('email')
    phone = request.form.get('phone')

    if not name or not email or not phone:
        return "All fields are required.", 400  # 👈 this prevents IntegrityError

    conn = sqlite3.connect('customers.db')
    c = conn.cursor()
    try:
        c.execute('INSERT INTO customers (name, email, phone) VALUES (?, ?, ?)', (name, email, phone))
        conn.commit()
    except sqlite3.IntegrityError as e:
        return f"Database Error: {str(e)}", 500
    finally:
        conn.close()

    return redirect('/')

# Edit customer
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_customer(id):
    if session.get('role') != 'admin':
        return 'Access denied', 403

    conn = sqlite3.connect('customers.db')
    c = conn.cursor()

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        c.execute('UPDATE customers SET name=?, email=?, phone=? WHERE id=?', (name, email, phone, id))
        conn.commit()
        conn.close()
        return redirect('/')

    c.execute('SELECT * FROM customers WHERE id=?', (id,))
    customer = c.fetchone()
    conn.close()
    return render_template('edit.html', customer=customer)

# Delete customer
@app.route('/delete/<int:id>')
def delete_customer(id):
    if session.get('role') != 'admin':
        return 'Access denied', 403

    conn = sqlite3.connect('customers.db')
    c = conn.cursor()
    c.execute('DELETE FROM customers WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

# Logout
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0')
if __name__ == '__main__':
    init_db()  # This will create the tables if not already created
    app.run(debug=True, host='0.0.0.0')
@app.route('/add', methods=['GET'])
def show_add_form():
    if session.get('role') != 'admin':
        return 'Access denied', 403
    return render_template('add.html')
@app.route('/add', methods=['GET'])
def show_add_form():
    if session.get('role') != 'admin':
        return 'Access denied', 403
    return render_template('add.html')
