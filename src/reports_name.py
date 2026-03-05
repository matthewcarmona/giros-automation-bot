import os

reports = []

with open("Rutas.txt", mode='r', encoding='utf8') as fp:
    for line in fp.readlines():
        parts = line.strip().split(';')
        if len(parts) >= 2:
            reports.append({
                "title": parts[0],
                "path": parts[1]
            })

with open("RutasNombre.txt", mode='r', encoding='utf8') as fp:
    lines = fp.readlines()

for report in reports:
    for line in lines:
        parts = line.strip().split(';')
        if len(parts) >= 2:
            if report.get('path') in parts[1]:
                report['report_name'] = parts[0]