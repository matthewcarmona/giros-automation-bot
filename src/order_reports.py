from os import mkdir, listdir
from os.path import join, exists, isdir
import datetime as dt
import shutil
import os

path = GetVar("workfolder_path")

reports_folder = join(path, "reports")

today = dt.datetime.today()
today_folder = join(reports_folder, today.strftime("%Y-%m-%d"))

if not exists(today_folder):
    mkdir(today_folder)

archivosAdjuntos = []

for file in listdir(reports_folder):

    full_path = join(reports_folder, file)

    if isdir(full_path):
        continue

    name, ext = os.path.splitext(file)

    if ext.lower() not in [".xls", ".xlsx", ".csv"]:
        continue

    new_name = f"{name}{today.strftime('%d-%b-%Y-%H-%M')}{ext}"
    new_path = join(today_folder, new_name)

    shutil.move(full_path, new_path)
    archivosAdjuntos.append(new_name)

SetVar('archivosadjuntos', archivosAdjuntos)