import os
import json

# ==============================
# VARIABLES BASE DINÁMICAS

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Cargar configuración de reportes desde config/Rutas.json
with open(os.path.join(BASE_DIR, "config", "Rutas.json"), encoding="utf-8") as f:
    reports = json.load(f)

# Checklist inicial
checklist = [
    {'report': 'reporteGirosEnviadosEstados', 'status': 'NA'},
    {'report': 'reporteGirosPagados', 'status': 'NA'},
    {'report': 'reporteGirosAnulados', 'status': 'NA'},
    {'report': 'reporteConciliacionGiros', 'status': 'NA'}
]

# ==============================
# VALIDAR REPORTES PENDIENTES

missing_reports = [
    report for report, item in zip(reports, checklist)
    if item.get('status') != "downloaded"
]

if missing_reports:
    print(f"{len(missing_reports)} reportes pendientes.")
    missing = True
else:
    print("No hay reportes pendientes.")
    missing = False

# Garantizar que siempre sea lista
missing_reports = missing_reports if missing_reports else []