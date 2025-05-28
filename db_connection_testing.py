from pymongo import MongoClient
from pprint import pprint
from urllib.parse import quote_plus

# Raw credentials
username = ""
password = ""

# Encode the password
encoded_password = quote_plus(password)

# Correct URI
MONGO_URI = f"mongodb+srv://{username}:{encoded_password}@cluster0.r7qrj.mongodb.net/Kunal?retryWrites=true&w=majority&appName=Cluster0"

# Connect and fetch data
client = MongoClient(MONGO_URI)
db = client["Kunal"]

print("📂 Collections and Sample Document:")
for collection_name in db.list_collection_names():
    print(f"\n🔹 {collection_name}")
    doc = db[collection_name].find_one()
    pprint(doc if doc else "No documents found")

client.close()
