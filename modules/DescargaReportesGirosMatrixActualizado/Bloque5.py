import os
import datetime as dt
import shutil

# ==============================
# RUTA BASE DINÁMICA

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
reports_path = os.path.join(BASE_DIR, "reports")

files_downloaded = []

# ==============================
# OBTENER ARCHIVOS DESCARGADOS

for file in os.listdir(reports_path):
    full_path = os.path.join(reports_path, file)
    if os.path.isfile(full_path):
        files_downloaded.append(file)

# ==============================
# CREAR CARPETA CON FECHA ACTUAL

today = dt.datetime.today()
folder_name = today.strftime("%Y-%m-%d")
folder = os.path.join(reports_path, folder_name)

if not os.path.exists(folder):
    os.mkdir(folder)

# ==============================
# RENOMBRAR Y MOVER ARCHIVOS

archivosAdjuntos = []
archivozip = []

timestamp = today.strftime('%d-%b-%Y-%H')

for file in files_downloaded:

    source_path = os.path.join(reports_path, file)

    name, extension = os.path.splitext(file)

    if name == "ReportesGiros" and extension == ".zip":
        new_name = f"{name}{timestamp}.zip"
        shutil.move(source_path, os.path.join(folder, new_name))
        archivozip.append(new_name)

    elif extension in [".xls", ".csv"]:
        new_name = f"{name}{timestamp}{extension}"
        shutil.move(source_path, os.path.join(folder, new_name))
        archivosAdjuntos.append(new_name)

# ==============================
# VARIABLES FINALES

archivozip_var = archivozip
archivosadjuntos_var = archivosAdjuntos

print('archivozip:', archivozip_var)
print('archivosadjuntos:', archivosadjuntos_var)