from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def get_location():
    data = {
        "classroom": "Cloud Lab",
        "latitude": 17.5449,
        "longitude": 78.5718
    }
    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
