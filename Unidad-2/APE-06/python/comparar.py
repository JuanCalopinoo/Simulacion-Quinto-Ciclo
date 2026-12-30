"""Compara las secuencias y los resultados de Python y Java."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parent.parent / "datos"
correcto = True

for nombre in "ABCD":
    py = pd.read_csv(DATOS / f"python_{nombre}.csv")
    java = pd.read_csv(DATOS / f"java_{nombre}.csv")
    diferencias = int((py.X != java.X).sum())
    correcto &= diferencias == 0 and len(py) == len(java)
    print(f"Configuración {nombre}: {diferencias} diferencias en {len(py)} valores")

py = pd.read_csv(DATOS / "resumen_python.csv")
java = pd.read_csv(DATOS / "resumen_java.csv")
iguales = np.allclose(py.iloc[:, 1:], java.iloc[:, 1:], atol=2e-6)
print("Estadísticos y valores p coinciden:", "Sí" if iguales else "NO")
sys.exit(0 if correcto and iguales else 1)
