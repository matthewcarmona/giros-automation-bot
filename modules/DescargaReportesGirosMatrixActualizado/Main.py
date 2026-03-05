import os
import traceback

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

bloques = [
    "Bloque1.py",
    "Bloque2.py",
    "Bloque3.py",
    "Bloque4.py",
    "Bloque5.py",
    "Bloque6.py",
    "Bloque7.py",
    "Bloque8.py"
]

for bloque in bloques:
    ruta = os.path.join(BASE_DIR, bloque)

    try:
        with open(ruta, encoding="utf-8") as f:
            exec(f.read(), globals())
    except Exception:
        print(f"Error ejecutando {bloque}")
        traceback.print_exc()
        break