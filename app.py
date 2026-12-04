import json
import os
from flask import Flask , jsonify

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VERSION_FILE = os.path.join(BASE_DIR, "version.json")

VERSION = "dev"
if os.path.exists(VERSION_FILE):
    with open(VERSION_FILE) as f:
        VERSION = json.load(f)["version"]

@app.route('/')
def home():
    return jsonify(message="Hello, Flask!")

@app.route('/health')
def health():
    return jsonify(status="ok", message="The app is healthy", version=VERSION)

@app.route('/divide/<int:x>/<int:y>')
def divide(x, y):
    result = x / y
    return jsonify(result=result)

@app.route('/multiply/<int:x>/<int:y>')
def multiply(x, y):
    result = x * y
    return jsonify(result=result)

@app.route('/add/<int:x>/<int:y>')
def add(x, y):
    result = x + y
    return jsonify(result=result)

@app.route('/sub/<int:x>/<int:y>')
def sub(x, y):
    result = x - y
    return jsonify(result=result)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 8081))
    app.run(host="0.0.0.0", port=port)