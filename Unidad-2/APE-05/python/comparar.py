"""Compara las secuencias de Python y Java valor por valor."""
import csv
import sys
from pathlib import Path

DATOS = Path(__file__).resolve().parent.parent / "datos"


def leer(nombre):
    with open(DATOS / nombre, newline="") as f:
        return list(csv.DictReader(f))


def main():
    correcto = True
    for semilla in (12345, 54321):
        py, java = leer(f"python_{semilla}.csv"), leer(f"java_{semilla}.csv")
        diferencias = sum(p != j for p, j in zip(py, java)) + abs(len(py) - len(java))
        correcto &= diferencias == 0

        print(f"\nSemilla {semilla}")
        print(f"{'n':>3} {'X Python':>12} {'X Java':>12}  ¿Igual?")
        for p, j in zip(py[:20], java[:20]):
            print(f"{p['n']:>3} {p['X']:>12} {j['X']:>12}  {'Sí' if p == j else 'NO'}")
        print(f"Diferencias en {len(py)} valores: {diferencias}")
    sys.exit(0 if correcto else 1)


if __name__ == "__main__":
    main()
