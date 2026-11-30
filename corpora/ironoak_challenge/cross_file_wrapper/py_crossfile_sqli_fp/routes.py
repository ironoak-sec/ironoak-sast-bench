from flask import Flask, request
from service import lookup_customer

app = Flask(__name__)

@app.get("/customer")
def get_customer():
    email = request.args.get("email", "")
    return lookup_customer(email)
