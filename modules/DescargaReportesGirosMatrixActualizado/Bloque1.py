from os.path import join, exists, dirname, abspath
import json
import time
import os

# Obtener automáticamente la ruta raíz del proyecto (Giros)
workfolder_path = dirname(dirname(abspath(__file__)))

# Archivo de log
logfile = join(workfolder_path, "log.txt")

# Ruta del archivo con las rutas de los reportes
reports_paths = join(workfolder_path, "config", "Rutas.json")

# Lista de chequeo
checklist = [
    {'report': 'reporteGirosEnviadosEstados', 'status': 'NA'},
    {'report': 'reporteGirosPagados', 'status': 'NA'},
    {'report': 'reporteGirosAnulados', 'status': 'NA'},
    {'report': 'reporteConciliacionGiros', 'status': 'NA'}
]

# Carpeta donde están los TXT reales
auto_reportes_folder = join(workfolder_path, "Auto Reportes Giros")

# Leer rutas de reportes
with open(reports_paths, mode='r', encoding='utf8') as file:
    reports = json.load(file)

# Leer credenciales desde config.json
with open(join(workfolder_path, "config.json"), mode='r', encoding='utf8') as file:
    credentials = json.load(file)

# Obtener hora de corte
hora_corte = time.strftime("%H")
if int(hora_corte) % 2 != 0:
    hora_corte = int(hora_corte) - 1
if hora_corte == 0:
    hora_corte = 24
if len(str(hora_corte)) == 1:
    hora_corte = "0" + str(hora_corte)
hora_corte = "00:00-" + str(hora_corte) + ":00"

globals().update({
    "workfolder_path": workfolder_path,
    "logfile": logfile,
    "reports_paths": reports_paths,
    "checklist": checklist,
    "auto_reportes_folder": auto_reportes_folder,
    "reports": reports,
    "credentials": credentials,
    "hora_corte": hora_corte
})