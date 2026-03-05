from os.path import join
import json

path = GetVar("workfolder_path")

with open(join(path, "config.json"), encoding='utf8') as fp:
    data = json.load(fp)

# Variables SMTP
SetVar("smtp_server", data['email']['smtp_server'])
SetVar("smtp_port", data['email']['smtp_port'])
SetVar("smtp_username", data['email']['smtp_username'])
SetVar("smtp_password", data['email']['smtp_password'])

# Definir configuración básica del correo directamente
email_settings = {
    "recipients": ["aprendiz.gestion@gruporeditos.com"],
    "subject": "Remito reportes de Giros $(fecha)"
}

email_message = """Buenas tardes

Remito reportes de Giros.

Cordialmente,
"""

SetVar("email_settings", email_settings)
SetVar("email_message", email_message)