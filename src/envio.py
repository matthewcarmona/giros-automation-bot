from email import encoders
import smtplib
from os.path import join
import datetime as dt
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase

path = GetVar('workfolder_path')

port = GetVar("smtp_port")
email_settings = GetVar("email_settings")
msg = GetVar("email_message")
server = GetVar("smtp_server")
username = GetVar("smtp_username")
password = GetVar("smtp_password")
archivosadjuntos = GetVar("archivosadjuntos")

today = dt.datetime.today().strftime("%Y-%m-%d")

message = MIMEMultipart()
message['From'] = username
message['To'] = ','.join(email_settings.get('recipients'))

subject = email_settings.get('subject').replace('$(fecha)', today)
message["Subject"] = subject

message.attach(MIMEText(msg, 'plain'))

folder = join(path, "reports", today)

for file in archivosadjuntos:
    file_path = join(folder, file)

    if not os.path.exists(file_path):
        print(f"Archivo no encontrado: {file}")
        continue

    with open(file_path, mode='rb') as part:
        excel_file = MIMEBase('application', 'octet-stream')
        excel_file.set_payload(part.read())

    encoders.encode_base64(excel_file)
    excel_file.add_header(
        'Content-Disposition',
        'attachment',
        filename=file
    )
    message.attach(excel_file)

try:
    with smtplib.SMTP(host=server, port=port, timeout=60) as conn:
        conn.starttls()
        conn.login(user=username, password=password)
        conn.sendmail(
            from_addr=username,
            to_addrs=email_settings.get('recipients'),
            msg=message.as_string()
        )
except Exception as e:
    print(f"Error enviando correo: {e}")
else:
    print("Correo enviado correctamente")