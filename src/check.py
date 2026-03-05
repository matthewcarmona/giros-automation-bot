reports = GetVar("reports")
checklist = GetVar("checklist")

missing_reports = [
    report for report, item in zip(reports, checklist)
    if item.get('status') != "downloaded"
]

if missing_reports:
    print(f"{len(missing_reports)} reportes pendientes.")
    SetVar("missing_reports", missing_reports)
    SetVar("missing", True)
else:
    print("No hay reportes pendientes.")
    SetVar("missing_reports", [])
    SetVar("missing", False)