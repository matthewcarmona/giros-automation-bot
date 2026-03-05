import os
import zipfile

# ==============================
# RUTA BASE DINÁMICA

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
folder = os.path.join(BASE_DIR, "reports")

# ==============================
# OBTENER ARCHIVOS .xls y .csv

files = [
    file for file in os.listdir(folder)
    if os.path.isfile(os.path.join(folder, file)) 
    and (file.endswith('.xls') or file.endswith('.csv'))
]

# ==============================
# CREAR / REEMPLAZAR ZIP

zip_path = os.path.join(folder, 'ReportesGiros.zip')

# Siempre recrea el zip (evita errores viejos)
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zfp:
    for file in files:
        zfp.write(
            filename=os.path.join(folder, file),
            arcname=file
        )

if files:
    print("Archivo zip creado correctamente.")
else:
    print("No hay archivos .xls o .csv para comprimir.")

print(f"Ruta del archivo zip: {zip_path}")