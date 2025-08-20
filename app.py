from flask import Flask, jsonify, render_template
import random

app = Flask(__name__)

# Starting user count
user_count = 100

@app.route("/")
def index():
    return render_template("index.html", count=user_count)

@app.route("/api/users/count")
def get_user_count():
    global user_count
    # Simulate user count increment for demo
    increment = random.choice([0, 1, 2])
    user_count += increment
    return jsonify({"count": user_count})

if __name__ == "__main__":
    app.run(debug=False)
