from kafka import KafkaProducer
import json
import datetime
import pandas as pd
from time import sleep

TOPIC_MAP = {
    "HeartRate":       "patient.heartrate",
    "Temperature":     "patient.temperature",
    "OxygenLevel":     "patient.oxygenlevel",
    "BloodPressure":   "patient.bloodpressure",
    "RespiratoryRate": "patient.respiratoryrate",
}

def get_alert_level(metric, value):
    thresholds = {
        "HeartRate":       {"warning": (50, 120),  "critical": (40, 150)},
        "Temperature":     {"warning": (37.2, 38.0),"critical": (35.0, 39.5)},
        "OxygenLevel":     {"warning": (93, 95),   "critical": (0, 90)},
        "BloodPressure":   {"warning": (120, 130), "critical": (70, 180)},
        "RespiratoryRate": {"warning": (10, 24),   "critical": (8, 30)},
    }
    t = thresholds.get(metric)
    if not t:
        return "normal"
    w_low, w_high = t["warning"]
    c_low, c_high = t["critical"]
    if value < c_low or value > c_high:
        return "critical"
    elif value < w_low or value > w_high:
        return "warning"
    return "normal"

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

data = pd.read_csv("../Data/sensors.csv")

for i in data.index:
    row = data.iloc[i].to_dict()
    metric = str(row.get("Metric", "Temperature"))
    value  = float(row.get("Value", row.get("temperature", 0)))
    alert_level = get_alert_level(metric, value)
    main_topic  = TOPIC_MAP.get(metric, "patient.temperature")
    doc = {
        "Timestamp":  str(row.get("Timestamp", datetime.datetime.now())),
        "PatientID":  str(row.get("PatientID", "P-0001")),
        "DeviceID":   str(row.get("DeviceID",  "DEV-001")),
        "Metric":     metric,
        "Value":      value,
        "Unit":       str(row.get("Unit", "")),
        "AlertLevel": alert_level,
    }
    producer.send(main_topic, doc)
    if alert_level == "critical":
        producer.send("patient.alerts.critical", doc)
        print(f"CRITICAL - {metric} = {value} -> {main_topic} + patient.alerts.critical")
    elif alert_level == "warning":
        producer.send("patient.alerts.warning", doc)
        print(f"WARNING  - {metric} = {value} -> {main_topic} + patient.alerts.warning")
    else:
        print(f"normal   - {metric} = {value} -> {main_topic}")
    sleep(1)

producer.flush()
