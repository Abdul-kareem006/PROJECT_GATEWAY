from app.kafka.kafka_client import send_to_kafka

send_to_kafka("test_topic", {"message": "Hello Kafka!"})
print("Message sent successfully!")
