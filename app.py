
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to My Flask Application!"

@app.route("/health")
def health():
    return jsonify({
        "status": "UP",
        "message": "Flask application is running"
    })

@app.route("/about")
def about():
    return jsonify({
        "application": "My Flask App",
        "version": "1.0",
        "framework": "Flask"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
