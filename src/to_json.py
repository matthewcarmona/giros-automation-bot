import json

with open("Rutas.json", mode='r', encoding='utf8') as fp:
    dict_list = json.load(fp)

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
        if len(parts) >= 2 and report.get('path') in parts[1]:
            report['report_name'] = parts[0]

for _dict in dict_list:
    for report in reports:
        if report.get('title') == _dict.get('title'):
            _dict["report_name"] = report.get('report_name')

with open("paths.json", mode='w', encoding='utf8') as file:
    json.dump(dict_list, file, allow_nan=False, ensure_ascii=False, indent=4)