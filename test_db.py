from app.db.client import supplier_collection

# Insert a sample supplier document
sample_supplier = {
    "company_name": "Test Robotics Ltd",
    "certifications": ["ISO9001"],
    "component_types": ["Motor", "Sensor"],
    "status": "PENDING_REVIEW"
}

# Insert into MongoDB
insert_result = supplier_collection.insert_one(sample_supplier)
print("Inserted Supplier ID:", insert_result.inserted_id)

# Fetch the document back
supplier = supplier_collection.find_one({"_id": insert_result.inserted_id})
print("Fetched Supplier:", supplier)
