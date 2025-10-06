# app/routes/test_kafka.py
from fastapi import APIRouter
from app.kafka.kafka_client import send_to_kafka

router = APIRouter()

@router.post("/send-kafka-test")
def send_kafka_test(message: str):
    send_to_kafka("test_topic", {"message": message})
    return {"status": "Message sent to Kafka", "message": message}
