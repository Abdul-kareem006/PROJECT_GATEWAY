from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
client = MongoClient(MONGO_URI)

# Correct database name
db = client.project_gateway_db

# Correct collection name
supplier_collection = db.suppliers

# Test fetching a document
print(supplier_collection.find_one())
