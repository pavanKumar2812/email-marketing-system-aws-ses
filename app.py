from flask import Flask
from flask_cors import CORS
from routes import register_routes
import os

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": os.getenv("FRONTEND_URL", "*")}})

@app.route("/")
def home():
    return "Email Marketing Backend is running"

register_routes(app)

if __name__ == "__main__":
    app.run(debug=True)