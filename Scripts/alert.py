from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "patient.alerts.critical",
    "patient.alerts.warning",
    group_id="alert-monitor-group",
    auto_offset_reset="earliest",
    bootstrap_servers="localhost:9092"
)

for msg in consumer:
    topic = msg.topic
    if topic == "patient.alerts.critical":
        print("CRITICAL ALERT DETECTED !")
    else:
        print("WARNING ALERT DETECTED !")
    print(f"   -> {msg.value.decode('utf-8')}")
