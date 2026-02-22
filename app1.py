from flask import Flask, render_template

app = Flask(__name__)

# Route for the Login page
@app.route('/')
@app.route('/login')
def login():
    return render_template('login.html')

# Route for the Register page
@app.route('/register')
def register():
    return render_template('register.html')

# Route for the Location page
@app.route('/location')
def location():
    return render_template('location.html')

if __name__ == '__main__':
    app.run(debug=True,port=5001)

