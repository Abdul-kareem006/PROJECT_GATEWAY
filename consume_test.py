from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "test_topic",
    bootstrap_servers="host.docker.internal:9092",  # <-- same here
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="test-group",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

for message in consumer:
    print("Received:", message.value)
