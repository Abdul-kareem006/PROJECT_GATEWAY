from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.db.client import supplier_collection
from app.kafka.kafka_client import send_to_kafka

router = APIRouter()

# Pydantic Models
class AuditSchedule(BaseModel):
    supplier_application_id: str
    audit_date: str

class AuditCompletion(BaseModel):
    supplier_application_id: str
    audit_result: str

# Stage 2: Schedule Audit
@router.post("/schedule_audit")
def schedule_audit(audit: AuditSchedule):
    application = supplier_collection.find_one({"supplier_application_id": audit.supplier_application_id})
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")

    update_data = {
        "status": "AUDIT_SCHEDULED",
        "audit_date": audit.audit_date
    }

    supplier_collection.update_one({"supplier_application_id": audit.supplier_application_id}, {"$set": update_data})

    # Convert ObjectId to string before sending to Kafka
    kafka_data = {**application, **update_data}
    kafka_data["_id"] = str(kafka_data["_id"])
    send_to_kafka("audit_scheduled", kafka_data)

    # Convert _id for API response too
    response = kafka_data.copy()
    return {"message": "Audit scheduled successfully", "application": response}


# Stage 3: Complete Audit
@router.post("/complete_audit")
def complete_audit(audit: AuditCompletion):
    application = supplier_collection.find_one({"supplier_application_id": audit.supplier_application_id})
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")

    if audit.audit_result.upper() not in ["PASS", "FAIL"]:
        raise HTTPException(status_code=400, detail="audit_result must be PASS or FAIL")

    status = "AUDIT_PASSED" if audit.audit_result.upper() == "PASS" else "AUDIT_FAILED"
    update_data = {
        "status": status,
        "audit_result": audit.audit_result.upper()
    }

    supplier_collection.update_one({"supplier_application_id": audit.supplier_application_id}, {"$set": update_data})

    # Convert ObjectId to string for Kafka
    kafka_data = {**application, **update_data}
    kafka_data["_id"] = str(kafka_data["_id"])
    send_to_kafka("audit_completed", kafka_data)

    response = kafka_data.copy()
    return {"message": f"Audit {status.lower()} successfully", "application": response}
