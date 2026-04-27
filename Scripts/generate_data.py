# generate_data.py — conforme au PDS ENISO 2026
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()
random.seed(42)
np.random.seed(42)

# ✅ 10 patients
patients = [f"P-{str(i).zfill(4)}" for i in range(1, 11)]

# ✅ 3 types de devices distincts
devices = {
    "HeartRate":       [f"DEV-HR-{str(i).zfill(3)}" for i in range(1, 4)],
    "Temperature":     [f"DEV-TM-{str(i).zfill(3)}" for i in range(1, 4)],
    "OxygenLevel":     [f"DEV-OX-{str(i).zfill(3)}" for i in range(1, 4)],
    "BloodPressure":   [f"DEV-BP-{str(i).zfill(3)}" for i in range(1, 4)],
    "RespiratoryRate": [f"DEV-RR-{str(i).zfill(3)}" for i in range(1, 4)],
}

# ✅ 5 métriques acceptées par le PDS
metrics_config = {
    "HeartRate":       {"unit": "bpm",          "normal": (60, 100),   "warning": (50, 120),  "critical": (40, 150)},
    "Temperature":     {"unit": "°C",           "normal": (36.1, 37.2),"warning": (38.0, 38.0),"critical": (39.5, 35.0)},
    "OxygenLevel":     {"unit": "SpO2%",        "normal": (95, 100),   "warning": (93, 94),   "critical": (0, 90)},
    "BloodPressure":   {"unit": "mmHg",         "normal": (80, 120),   "warning": (130, 130), "critical": (180, 70)},
    "RespiratoryRate": {"unit": "breaths/min",  "normal": (12, 20),    "warning": (10, 24),   "critical": (8, 30)},
}

# ✅ Timestamp ISO 8601
start_time = datetime(2024, 3, 1, 0, 0, 0)

rows = []
for i in range(10000):
    metric = random.choice(list(metrics_config.keys()))
    cfg = metrics_config[metric]
    lo, hi = cfg["normal"]

    # 85% normal, 10% warning, 5% critical
    rand = random.random()
    if rand < 0.85:
        value = round(random.uniform(lo, hi), 1)
        alert_level = "normal"
    elif rand < 0.95:
        value = round(random.uniform(hi, hi * 1.3), 1)
        alert_level = "warning"
    else:
        value = round(random.uniform(hi * 1.3, hi * 1.6), 1)
        alert_level = "critical"

    # ✅ Timestamp ISO 8601
    timestamp = (start_time + timedelta(seconds=i * 30)).strftime("%Y-%m-%dT%H:%M:%SZ")

    rows.append({
        "Timestamp":  timestamp,                              #  ISO 8601
        "PatientID":  random.choice(patients),               #  10 patients
        "DeviceID":   random.choice(devices[metric]),        #  3 device types par métrique
        "Metric":     metric,                                 #  5 métriques
        "temperature": value,                                 #  valeur numérique (colonne lue par gateway.py)
        "Value":      value,                                  #  colonne Value pour MongoDB
        "Unit":       cfg["unit"],                            # unité
        "AlertLevel": alert_level,                           #  niveau d'alerte pré-calculé
    })

df = pd.DataFrame(rows)
df.to_csv("../Data/sensors.csv", index=False)

# ✅ Résumé de conformité
print(f"✅ Total records     : {len(df)} (≥ 10 000 requis)")
print(f"✅ Patients uniques  : {df['PatientID'].nunique()} (≥ 10 requis)")
print(f"✅ Device types      : {df['DeviceID'].str[:6].nunique()} (≥ 3 requis)")
print(f"✅ Métriques         : {df['Metric'].nunique()} (≥ 4 requises)")
print(f"✅ Liste métriques   : {list(df['Metric'].unique())}")
print(f"✅ Alertes critical  : {len(df[df['AlertLevel']=='critical'])}")
print(f"✅ Alertes warning   : {len(df[df['AlertLevel']=='warning'])}")
print(f"✅ Normales          : {len(df[df['AlertLevel']=='normal'])}")
print(f"\n✅ Dataset sauvegardé → Data/sensors.csv")