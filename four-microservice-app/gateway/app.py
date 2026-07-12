from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"service": "gateway", "message": "Hello from gateway"})

@app.route("/auth")
def auth():
    return requests.get("http://auth:8001/").text

@app.route("/user")
def user():
    return requests.get("http://user:8002/").text

@app.route("/order")
def order():
    return requests.get("http://order:8003/").text

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
