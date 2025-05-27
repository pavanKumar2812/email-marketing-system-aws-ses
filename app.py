from flask import Flask
from flask_cors import CORS
from routes import register_routes
from scheduler import start_scheduler

import os

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": os.getenv("FRONTEND_URL", "*")}})

@app.route("/")
def home():
    return "Email Marketing Backend is running"

register_routes(app)

if __name__ == "__main__":
    # Start scheduler before starting Flask server
    start_scheduler()
    app.run(debug=True)
