from flask import Flask, flash, render_template, request, redirect, session, url_for
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "secret123"
DB_NAME = "users.db"

# -----------------------------
# Initialize Database if Missing
# -----------------------------
def init_db():
    if not os.path.exists(DB_NAME):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)
        conn.commit()
        conn.close()
        print("Database created successfully.")

init_db()

# -----------------------------
# ROUTES
# -----------------------------


app.route('/register', methods=['GET', 'POST'])
def register_page():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        confirm = request.form['confirm']

        if password != confirm:
            flash("Passwords do not match.")
            return redirect(url_for('register_page'))

        try:
            conn = sqlite3.connect('database.db')
            cursor = conn.cursor()
            cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
            conn.close()

            flash("Registration successful! You can now log in.")
            return redirect(url_for('login_page'))

        except sqlite3.IntegrityError:
            flash("Username already exists.")
            return redirect(url_for('register_page'))

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login_page():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            session['username'] = username
            flash("Login successful!")
            return redirect(url_for('dashboard'))
        else:
            flash(" Invalid username or password.")
            return redirect(url_for('login_page'))

    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'username' in session:
        return render_template('home.html', username=session['username'])
    else:
        flash(" Please log in first.")
        return redirect(url_for('login_page'))



@app.route('/logout')
def logout():
    session.pop('username', None)
    flash(" You have been logged out.")
    return redirect(url_for('login_page'))



@app.route('/')
def homepage():
    return render_template('home.html')

# Route for About Us page
@app.route('/about')
def about_page():
    return render_template('about_us.html')

# Route for Product page
@app.route('/product')
def product_page():
    return render_template('product.html')

# Route for Aircon 1 page
@app.route('/aircon1')
def aircon1_page():
    return render_template('aircon1.html')


if __name__ == '__main__':
    app.run(debug=True)
