import os
from pymongo import MongoClient
from dotenv import load_dotenv
from urllib.parse import quote_plus

load_dotenv()

username = quote_plus(os.getenv("MONGO_USERNAME", ""))
password = quote_plus(os.getenv("MONGO_PASS", ""))
DB_NAME = os.getenv("MONGO_DB_NAME", "email_marketing_db")

MONGO_URI = os.getenv("MONGO_URI") or f"mongodb+srv://{username}:{password}@your-cluster.mongodb.net/?retryWrites=true&w=majority"

if not password:
    raise ValueError("MongoDB password is required.")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
