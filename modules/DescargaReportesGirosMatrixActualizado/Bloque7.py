import os
import datetime as dt

# ==============================
# RUTA BASE DINÁMICA

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

# ==============================
# FECHA ACTUAL

now = dt.datetime.now()
fecha_actual = now.strftime("%Y-%m-%d")

# Carpeta del día
folder_path = os.path.join(REPORTS_DIR, fecha_actual)

# ==============================
# ARCHIVO TXT A CREAR

file_path = os.path.join(folder_path, "nombreHojasHoras.txt")

# ==============================
# CONTENIDO (archivos reales generados)

file_content = [f"{archivo}\n" for archivo in archivosadjuntos_var]

# ==============================
# ESCRIBIR ARCHIVO

try:
    with open(file_path, "w", encoding="utf-8") as file:
        file.writelines(file_content)

    print(f"Archivo nombreHojasHoras.txt creado correctamente en {folder_path}")

except Exception as e:
    print(f"Error al crear el archivo TXT: {e}")