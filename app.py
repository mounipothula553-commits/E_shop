from flask import Flask
app= Flask(__name__)
@app.route("/")
def home():
    return "welcome to shop"
@app.route("/login")
def login():
    return "Login coming soon"
@app.route("/products")
def products():
    return "products coming soon"
@app.route("/cart")
def cart():
    return "carts coming soon"
if __name__== "__main__":
    app.run()
    