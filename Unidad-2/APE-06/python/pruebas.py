"""APE-06: validación de un LCG con Chi-cuadrado y Kolmogorov-Smirnov."""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

N, K, ALFA = 10_000, 10, 0.05
# nombre: (semilla, a, c, m)
CONFIGS = {
    "A": (12345, 1664525, 1013904223, 2**32),
    "B": (54321, 1664525, 1013904223, 2**32),
    "C": (7, 5, 3, 64),
    "D": (1, 13, 0, 64),
}
BASE = Path(__file__).resolve().parent.parent


def lcg(semilla, a, c, m, n=N):
    x, xs = semilla, []
    for _ in range(n):
        x = (a * x + c) % m
        xs.append(x)
    return np.array(xs), np.array(xs) / m


def p_chi(chi2, gl):
    """P(Chi2 >= chi2) mediante la gamma incompleta regularizada."""
    s, x = gl / 2, chi2 / 2
    if x <= 0:
        return 1.0
    factor = math.exp(-x + s * math.log(x) - math.lgamma(s))
    if x < s + 1:  # serie
        termino = suma = 1 / s
        for i in range(1, 1000):
            termino *= x / (s + i)
            suma += termino
        return max(0.0, 1 - suma * factor)
    f = 0.0  # fracción continua
    for i in range(200, 0, -1):
        f = i * (s - i) / (x - s + 2 * i + 1 + f)
    return factor / (x - s + 1 + f)


def p_ks(d, n):
    """Valor p asintótico de Kolmogorov (con corrección para n finito)."""
    lam = (math.sqrt(n) + 0.12 + 0.11 / math.sqrt(n)) * d
    if lam < 0.2:
        return 1.0
    suma = sum((-1) ** (j - 1) * math.exp(-2 * j * j * lam * lam) for j in range(1, 101))
    return min(1.0, max(0.0, 2 * suma))


def chi_cuadrado(u):
    observadas = np.bincount(np.minimum((u * K).astype(int), K - 1), minlength=K)
    esperada = len(u) / K
    chi2 = float(((observadas - esperada) ** 2 / esperada).sum())
    return observadas, esperada, chi2, p_chi(chi2, K - 1)


def kolmogorov(u):
    orden, n = np.sort(u), len(u)
    i = np.arange(1, n + 1)
    d = float(max((i / n - orden).max(), (orden - (i - 1) / n).max()))
    return d, p_ks(d, n)


def decision(p):
    return "No se rechaza H0" if p >= ALFA else "Se rechaza H0"


def graficar(nombre, u, observadas, esperada):
    fig, (e1, e2) = plt.subplots(1, 2, figsize=(11, 4))
    e1.bar(np.arange(K) / K, observadas, width=1 / K, align="edge", edgecolor="black")
    e1.axhline(esperada, color="red", label="Esperada")
    e1.set(title=f"Config. {nombre}: frecuencias", xlabel="Intervalo", ylabel="Frecuencia")
    e1.legend()
    orden = np.sort(u)
    e2.step(orden, np.arange(1, len(u) + 1) / len(u), where="post", label="Empírica")
    e2.plot([0, 1], [0, 1], "r--", label="Teórica U(0,1)")
    e2.set(title="Distribución acumulada", xlabel="x", ylabel="F(x)")
    e2.legend()
    fig.tight_layout()
    fig.savefig(BASE / "graficas" / f"config_{nombre}.png", dpi=110)
    plt.close(fig)


def main():
    (BASE / "datos").mkdir(exist_ok=True)
    (BASE / "graficas").mkdir(exist_ok=True)
    resumen = []
    for nombre, config in CONFIGS.items():
        x, u = lcg(*config)
        pd.DataFrame({"n": range(1, N + 1), "X": x, "U": u}).to_csv(
            BASE / "datos" / f"python_{nombre}.csv", index=False, float_format="%.10f")
        obs, esp, chi2, p1 = chi_cuadrado(u)
        d, p2 = kolmogorov(u)
        graficar(nombre, u, obs, esp)

        print(f"\nConfiguración {nombre}: semilla, a, c, m = {config}")
        print("Primeros 10:", " ".join(f"{v:.6f}" for v in u[:10]))
        print("Observadas:", obs.tolist(), "| Esperada:", esp)
        print(f"Chi2 = {chi2:.4f}, gl = {K - 1}, p = {p1:.6f} -> {decision(p1)}")
        print(f"KS D = {d:.6f}, p = {p2:.6f} -> {decision(p2)}")
        resumen.append([nombre, chi2, p1, d, p2, len(np.unique(x))])

    tabla = pd.DataFrame(resumen, columns=["config", "chi2", "p_chi2", "D", "p_ks", "distintos"])
    tabla.to_csv(BASE / "datos" / "resumen_python.csv", index=False, float_format="%.6f")


if __name__ == "__main__":
    main()
