import os
import json
import smtplib
import datetime as dt
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

# ==============================
# RUTA BASE

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_PATH = os.path.join(BASE_DIR, "config.json")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

# ==============================
# CARGAR CONFIGURACIÓN

with open(CONFIG_PATH, encoding="utf-8") as f:
    config = json.load(f)

email_config = config["email"]

smtp_server = email_config["smtp_server"]
smtp_port = email_config["smtp_port"]
smtp_username = email_config["smtp_username"]
smtp_password = email_config["smtp_password"]

# ==============================
# FECHA Y ARCHIVO ZIP

now = dt.datetime.now()
fecha_actual = now.strftime("%Y-%m-%d")
timestamp = now.strftime("%d-%b-%Y-%H")

archivozip = f"ReportesGiros{timestamp}.zip"
zip_path = os.path.join(REPORTS_DIR, fecha_actual, archivozip)

# ==============================
# CREAR MENSAJE

mensaje = f"""Buenas tardes

Remito reportes de Giros Enviados, Pagados y Anulados de Reditos {now.strftime("%Y-%b-%d, %H")}

Cualquier duda o inquietud con la información reportada contactar adjuntando evidencia.

Cordialmente,
"""

msg = MIMEMultipart()
msg["From"] = smtp_username
msg["To"] = smtp_username  # Puedes cambiar luego
msg["Subject"] = f"Reportes Giros {now.strftime('%Y-%b-%d %H')}"

msg.attach(MIMEText(mensaje, "plain", "utf-8"))

# ==============================
# ADJUNTAR ZIP

with open(zip_path, "rb") as f:
    part = MIMEBase("application", "octet-stream")
    part.set_payload(f.read())
    encoders.encode_base64(part)
    part.add_header(
        "Content-Disposition",
        f'attachment; filename="{archivozip}"'
    )
    msg.attach(part)

# ==============================
# ENVIAR CORREO

try:
    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(smtp_username, smtp_password)
        server.sendmail(smtp_username, smtp_username, msg.as_string())

    print("Correo enviado correctamente.")

except Exception as e:
    print(f"Error al enviar el correo: {e}")