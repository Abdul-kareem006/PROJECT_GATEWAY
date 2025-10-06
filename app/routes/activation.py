from fastapi import APIRouter, HTTPException
from app.models.supplier import SupplierActivation
from app.db.client import supplier_collection
from app.utils.id_generator import generate_id  # ✅ already correct
from app.kafka.kafka_client import send_to_kafka  # ✅ NEW: import Kafka producer

router = APIRouter()

# -------------------------------------------
# Stage 3 + 4: Supplier Activation + Kafka Event
# -------------------------------------------
@router.post("/activate")
def activate_supplier(data: SupplierActivation):
    # Step 1: Find supplier application by ID
    application = supplier_collection.find_one({"supplier_application_id": data.supplier_application_id})
    if not application:
        raise HTTPException(status_code=404, detail="Supplier application not found")

    # Step 2: Generate unique supplier_id if not provided
    supplier_id = data.supplier_id or generate_id()

    # Step 3: Update status to ACTIVE and store supplier_id
    update_data = {
        "status": "ACTIVE",
        "supplier_id": supplier_id
    }
    supplier_collection.update_one(
        {"supplier_application_id": data.supplier_application_id},
        {"$set": update_data}
    )

    # Step 4: Send Kafka event
    event_message = {
        "event_type": "supplier_activated",
        "supplier_application_id": data.supplier_application_id,
        "supplier_id": supplier_id,
        "status": "ACTIVE"
    }
    send_to_kafka("supplier_events", event_message)  # ✅ topic name

    # Step 5: Return response
    return {
        "message": "Supplier activated & event sent to Kafka",
        "supplier_id": supplier_id
    }
