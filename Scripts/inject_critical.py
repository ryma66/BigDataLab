from kafka import KafkaProducer
import json
import datetime

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

critical_data = {
    "Timestamp":  datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ"),
    "PatientID":  "P-0001",
    "DeviceID":   "DEV-HR-001",
    "Metric":     "HeartRate",
    "Value":      200.0,
    "Unit":       "bpm",
    "AlertLevel": "critical"
}

producer.send("patient.alerts.critical", critical_data)
producer.flush()

print("ALERTE CRITIQUE INJECTEE !")
print(f"  Patient  : {critical_data['PatientID']}")
print(f"  Metrique : {critical_data['Metric']}")
print(f"  Valeur   : {critical_data['Value']} {critical_data['Unit']}")
print(f"  Topic    : patient.alerts.critical")
