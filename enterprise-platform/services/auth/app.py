from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"service": "auth", "status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8001)
