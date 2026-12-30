"""APE-09: método de aceptación-rechazo de Von Neumann."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

SEMILLA = 12345
TAMANOS = (1000, 5000, 10000)
# nombre: (exponente k de f(x) = (k+1) x^k, constante M)
DISTRIBUCIONES = {"f_2x": (1, 2), "f_3x2": (2, 3)}
BASE = Path(__file__).resolve().parent.parent


def simular(n, k, m, rng):
    x = rng.random(n)            # candidatos de g(x) = 1
    u = rng.random(n)
    f = (k + 1) * x**k
    aceptado = u <= f / m        # g(x) = 1
    return x, u, aceptado


def graficar(nombre, n, k, m, x, u, aceptado):
    t = np.linspace(0, 1, 200)
    f = (k + 1) * t**k
    fig, (e1, e2) = plt.subplots(1, 2, figsize=(12, 4.5))
    e1.scatter(x[aceptado], m * u[aceptado], s=2, color="green", label="Aceptados")
    e1.scatter(x[~aceptado], m * u[~aceptado], s=2, color="red", label="Rechazados")
    e1.plot(t, f, color="black", label="f(x)")
    e1.axhline(m, color="blue", linestyle="--", label="M·g(x)")
    e1.set(title=f"Aceptados y rechazados (N={n})", xlabel="x", ylabel="M·U")
    e1.legend(loc="center left")
    e2.hist(x[aceptado], bins=20, density=True, edgecolor="black", label="Aceptados")
    e2.plot(t, f, color="red", label="f(x)")
    e2.set(title="Histograma y curva teórica", xlabel="x", ylabel="Densidad")
    e2.legend()
    fig.tight_layout()
    fig.savefig(BASE / "graficas" / f"{nombre}_{n}.png", dpi=110)
    plt.close(fig)


def main():
    (BASE / "graficas").mkdir(exist_ok=True)
    (BASE / "datos").mkdir(exist_ok=True)
    filas = ["distribucion,N,aceptados,rechazados,eficiencia,teorica,media,media_teorica,p_ks"]
    rng = np.random.default_rng(SEMILLA)
    for nombre, (k, m) in DISTRIBUCIONES.items():
        print(f"\n{nombre}  (M = {m}, eficiencia teórica {100 / m:.2f} %)")
        print(f"{'N':>6} {'Aceptados':>10} {'Rechazados':>11} {'Eficiencia':>11} {'p KS':>8}")
        for n in TAMANOS:
            x, u, ok = simular(n, k, m, rng)
            muestra = x[ok]
            na = len(muestra)
            eficiencia = 100 * na / n
            # la distribución acumulada objetivo es F(x) = x^(k+1)
            p = stats.kstest(muestra, lambda v: v ** (k + 1)).pvalue
            print(f"{n:>6} {na:>10} {n - na:>11} {eficiencia:>10.2f}% {p:>8.4f}")
            filas.append(f"{nombre},{n},{na},{n - na},{eficiencia:.2f},{100 / m:.2f},"
                         f"{muestra.mean():.4f},{(k + 1) / (k + 2):.4f},{p:.4f}")
            graficar(nombre, n, k, m, x, u, ok)
    (BASE / "datos" / "resultados_python.csv").write_text("\n".join(filas) + "\n")


if __name__ == "__main__":
    main()
