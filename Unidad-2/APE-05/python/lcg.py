"""APE-05: Generador Congruencial Lineal (LCG) en Python."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # guarda las gráficas sin abrir ventanas
import matplotlib.pyplot as plt

A = 1664525
C = 1013904223
M = 2**32
SEMILLAS = (12345, 54321)  # la de la guía y la segunda para comparar
N = 10_000

BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "datos"
GRAFICAS = BASE / "graficas"


def generar(semilla, n=N):
    """Devuelve X(1)..X(n) a partir de X(0) = semilla."""
    x, valores = semilla, []
    for _ in range(n):
        x = (A * x + C) % M
        valores.append(x)
    return valores


def periodo_completo():
    """Teorema de Hull-Dobell para m = 2^32: c impar y (a - 1) múltiplo de 4."""
    return C % 2 == 1 and (A - 1) % 4 == 0


def guardar_csv(semilla, valores):
    with open(DATOS / f"python_{semilla}.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["n", "X", "U"])
        for n, x in enumerate(valores, 1):
            w.writerow([n, x, f"{x / M:.10f}"])


def graficar(semilla, valores):
    u = [x / M for x in valores]
    fig, ejes = plt.subplots(3, 1, figsize=(9, 11))
    ejes[0].plot(range(1, 201), u[:200], marker=".", linewidth=0.8)
    ejes[0].set(title=f"Secuencia (primeros 200), semilla {semilla}", xlabel="n", ylabel="U(n)")
    ejes[1].hist(u, bins=20, edgecolor="black")
    ejes[1].set(title="Histograma de los 10 000 valores", xlabel="U", ylabel="Frecuencia")
    ejes[2].scatter(u[:-1], u[1:], s=1)
    ejes[2].set(title="Dispersión de pares consecutivos", xlabel="U(n)", ylabel="U(n+1)")
    fig.tight_layout()
    fig.savefig(GRAFICAS / f"secuencia_{semilla}.png", dpi=120)
    plt.close(fig)


def main():
    DATOS.mkdir(exist_ok=True)
    GRAFICAS.mkdir(exist_ok=True)
    secuencias = {}
    for semilla in SEMILLAS:
        valores = generar(semilla)
        secuencias[semilla] = valores
        guardar_csv(semilla, valores)
        graficar(semilla, valores)
        media = sum(valores) / N / M
        varianza = sum((x / M - media) ** 2 for x in valores) / (N - 1)
        print(f"\nSemilla {semilla}")
        print(f"{'n':>3} {'X(n)':>12} {'U(n)':>14}")
        for n, x in enumerate(valores[:20], 1):
            print(f"{n:>3} {x:>12} {x / M:>14.10f}")
        print(f"Media: {media:.6f} (teórica 0.5)")
        print(f"Varianza: {varianza:.6f} (teórica {1 / 12:.6f})")
        print(f"Valores repetidos en {N}: {N - len(set(valores))}")

    s1, s2 = SEMILLAS
    iguales = sum(p == q for p, q in zip(secuencias[s1], secuencias[s2]))
    print(f"\nPosiciones iguales entre semillas {s1} y {s2}: {iguales} de {N}")
    print("Período completo (2^32 = 4294967296):", "SÍ" if periodo_completo() else "NO")


if __name__ == "__main__":
    main()
