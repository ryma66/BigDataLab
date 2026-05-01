from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "patient.heartrate",
    "patient.temperature",
    "patient.oxygenlevel",
    "patient.bloodpressure",
    "patient.respiratoryrate",
    group_id="data-consumer-group",
    auto_offset_reset="earliest",
    bootstrap_servers="localhost:9092"
)

for msg in consumer:
    print(f"[{msg.topic}] {msg.value.decode('utf-8')}")
