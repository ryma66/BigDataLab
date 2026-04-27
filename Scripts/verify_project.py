# verify_project.py — Vérification complète du projet
import pandas as pd

print("=" * 55)
print("   VÉRIFICATION DES EXIGENCES DU PROJET")
print("=" * 55)

df = pd.read_csv("../Data/sensors.csv")

# ─── 1. Nombre de records ───
total = len(df)
status = "✅" if total >= 10000 else "❌"
print(f"\n{status} Records total    : {total} (minimum 10 000)")

# ─── 2. Nombre de patients ───
patients = df['PatientID'].nunique()
status = "✅" if patients >= 10 else "❌"
print(f"{status} Patients uniques  : {patients} (minimum 10)")
print(f"   └── {list(df['PatientID'].unique())}")

# ─── 3. Types de devices ───
device_types = df['DeviceID'].str[:6].unique()
status = "✅" if len(device_types) >= 3 else "❌"
print(f"{status} Types de devices  : {len(device_types)} (minimum 3)")
print(f"   └── {list(device_types)}")

# ─── 4. Métriques distinctes ───
metrics = df['Metric'].unique()
status = "✅" if len(metrics) >= 4 else "❌"
print(f"{status} Métriques         : {len(metrics)} (minimum 4)")
print(f"   └── {list(metrics)}")

# ─── 5. Colonnes obligatoires ───
required_cols = ['Timestamp', 'PatientID', 'DeviceID', 'Metric', 'Value', 'Unit']
missing = [c for c in required_cols if c not in df.columns]
status = "✅" if not missing else "❌"
print(f"{status} Colonnes requises : {'OK' if not missing else f'MANQUANTES: {missing}'}")

# ─── 6. Distribution des alertes ───
if 'AlertLevel' in df.columns:
    counts = df['AlertLevel'].value_counts()
    print(f"\n✅ Distribution alertes :")
    for level, count in counts.items():
        print(f"   └── {level:10s} : {count} records")

print("\n" + "=" * 55)
print("   RÉSUMÉ")
print("=" * 55)
all_ok = total >= 10000 and patients >= 10 and len(device_types) >= 3 and len(metrics) >= 4
if all_ok:
    print("✅ TOUTES LES EXIGENCES SONT RESPECTÉES !")
else:
    print("❌ Certaines exigences ne sont PAS respectées.")
print("=" * 55)