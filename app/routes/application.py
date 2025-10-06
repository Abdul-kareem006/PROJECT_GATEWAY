from fastapi import APIRouter, HTTPException
from app.models.supplier import SupplierApplicationCreate, SupplierApplicationDB
from app.db.client import supplier_collection
from app.utils.id_generator import generate_id

router = APIRouter()

@router.post("/submit_application", response_model=SupplierApplicationDB)
def submit_application(application: SupplierApplicationCreate):
    # Generate unique ID
    application_id = generate_id()
    
    # Create the full application document
    application_data = {
        "supplier_application_id": application_id,
        "company_name": application.company_name,
        "certifications": application.certifications,
        "component_types": application.component_types,
        "status": "PENDING_REVIEW"
    }
    
    # Insert into MongoDB
    result = supplier_collection.insert_one(application_data)
    if not result.inserted_id:
        raise HTTPException(status_code=500, detail="Failed to create application")
    
    return application_data
