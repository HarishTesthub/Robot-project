from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"service": "auth", "message": "Hello from auth service"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8001)
