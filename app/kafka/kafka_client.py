from kafka import KafkaProducer
import json

producer = None  # global placeholder

def get_producer():
    global producer
    if producer is None:
        producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

    return producer

def send_to_kafka(topic: str, message: dict):
    p = get_producer()
    p.send(topic, value=message)
    p.flush()
