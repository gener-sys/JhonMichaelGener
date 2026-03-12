from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "Hello! My API is working."
    })

@app.route('/info')
def info():
    return jsonify({
        "name": "Jhon Michael Gener",
        "project": "Flask API Deployment"
    })

if __name__ == "__main__":
    app.run()
