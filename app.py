from flask import Flask
import redis

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, Flask!"

r = redis.Redis(host='redis', port=6379, db=0)

@app.route("/redis")
def index():
    r.set("message", "Hello from Flask!")
    return r.get("message").decode()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)