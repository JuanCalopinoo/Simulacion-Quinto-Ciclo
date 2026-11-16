"""Graficas a partir de resultados reales de la ejecucion."""
from __future__ import annotations
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from montecarlo import ParkMiller


def graficar(csv: Path, destino: Path, semilla: int = 42) -> None:
    destino.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(csv).sort_values("N")
    n = df["N"].to_numpy()
    pi = df["pi_python"].to_numpy()
    err = df["error_absoluto"].to_numpy()
    tp = df["tiempo_python_s"].to_numpy()
    tj = df["tiempo_java_s"].to_numpy()

    fig, ax = plt.subplots(figsize=(8.7, 5.2))
    ax.plot(n, pi, "o-", lw=2, label="Monte Carlo: Python / Java")
    ax.axhline(math.pi, color="crimson", ls="--", label=f"pi real = {math.pi:.8f}")
    ax.set_xscale("log")
    ax.set_xticks(n)
    ax.set_xticklabels([f"{x:,}".replace(",", " ") for x in n])
    ax.set(xlabel="Número de puntos (N)", ylabel="Estimación de π", title="Estimación de π según el tamaño de muestra")
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(destino / "01_estimacion_pi.png", dpi=170)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8.7, 5.2))
    ax.plot(n, err, "o-", lw=2, label="Error absoluto observado")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xticks(n)
    ax.set_xticklabels([f"{x:,}".replace(",", " ") for x in n])
    ax.set(xlabel="Número de puntos (N)", ylabel="|π estimado - π real|", title="Error absoluto frente a tamaño de muestra")
    ax.grid(alpha=0.25, which="both")
    ax.legend()
    fig.tight_layout()
    fig.savefig(destino / "02_error_absoluto.png", dpi=170)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8.7, 5.2))
    ax.plot(n, tp, "o-", lw=2, label="Python")
    ax.plot(n, tj, "s-", lw=2, label="Java")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xticks(n)
    ax.set_xticklabels([f"{x:,}".replace(",", " ") for x in n])
    ax.set(xlabel="Número de puntos (N)", ylabel="Tiempo de simulación (s)", title="Comparación de tiempos: Python vs Java")
    ax.grid(alpha=0.25, which="both")
    ax.legend()
    fig.tight_layout()
    fig.savefig(destino / "03_tiempos_python_java.png", dpi=170)
    plt.close(fig)

    rng = ParkMiller(semilla)
    n_dibujo = 1000
    xy = np.empty((n_dibujo, 2), dtype=float)
    for i in range(n_dibujo):
        xy[i, 0] = rng.siguiente_real()
        xy[i, 1] = rng.siguiente_real()
    dentro = (xy[:, 0] ** 2 + xy[:, 1] ** 2) <= 1
    theta = np.linspace(0, math.pi / 2, 200)
    fig, ax = plt.subplots(figsize=(6.5, 6))
    ax.scatter(xy[dentro, 0], xy[dentro, 1], s=8, alpha=0.65, label=f"Dentro ({dentro.sum()})")
    ax.scatter(xy[~dentro, 0], xy[~dentro, 1], s=8, alpha=0.65, label=f"Fuera ({(~dentro).sum()})")
    ax.plot(np.cos(theta), np.sin(theta), color="black", lw=1.7, label="Arco: x² + y² = 1")
    ax.set(xlabel="x", ylabel="y", xlim=(0, 1), ylim=(0, 1), title="Experimento Monte Carlo (N = 1 000)")
    ax.set_aspect("equal")
    ax.legend(loc="lower left")
    ax.grid(alpha=0.2)
    fig.tight_layout()
    fig.savefig(destino / "04_puntos_cuarto_circulo.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    raiz = Path(__file__).resolve().parent.parent
    graficar(raiz / "datos" / "resultados_comparados.csv", raiz / "graficas")
