from flask import Flask, render_template

app = Flask(__name__)

# Route for Home page
@app.route('/')
def home():
    return render_template('HOME.html')

# Route for About Us page
@app.route('/about')
def about():
    return render_template('ABOUT US.html')

# Route for Product page
@app.route('/product')
def product():
    return render_template('PRODUCT.html')

# Route for Login page
@app.route('/login')
def login():
    return render_template('LOGIN.html')

if __name__ == '__main__':
    app.run(debug=True)
