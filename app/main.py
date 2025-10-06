from fastapi import FastAPI
from app.routes import application, audit, activation   # ✅ keep existing routers
from app.kafka.kafka_client import get_producer  # ✅ lazy Kafka initialization

app = FastAPI(
    title="Project Gateway API",
    description="Backend for Project Gateway: Supplier Onboarding & Qualification",
    version="1.0.0"
)

# Include Routers
app.include_router(application.router, prefix="/api/supplier", tags=["Supplier Applications"])
app.include_router(audit.router, prefix="/api/audit", tags=["Audit Scheduling"])
app.include_router(activation.router, prefix="/api/activation", tags=["Supplier Activation"])  # ✅

@app.get("/")
def root():
    return {"message": "Project Gateway Backend is running"}

@app.get("/health")
def health_check():
    # Optional: Test Kafka connectivity
    try:
        producer = get_producer()
        producer.bootstrap_connected()  # checks if Kafka broker is available
        kafka_status = "connected"
    except Exception:
        kafka_status = "not connected"
    
    return {"status": "ok", "kafka": kafka_status}
