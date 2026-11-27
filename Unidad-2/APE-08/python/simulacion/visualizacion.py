"""Gráficas de las muestras uniformes y exponenciales."""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Permite guardar las gráficas también en entornos sin pantalla.
import matplotlib.pyplot as plt
import numpy as np
from numpy.typing import ArrayLike


class VisualizadorResultados:
    """Construye y guarda los histogramas solicitados en la guía."""

    def __init__(self, carpeta_salida: str | Path) -> None:
        self.carpeta_salida = Path(carpeta_salida)
        self.carpeta_salida.mkdir(parents=True, exist_ok=True)

    def graficar_uniformes(self, uniformes: ArrayLike) -> Path:
        """Guarda el histograma de la muestra U(0, 1)."""
        valores = np.asarray(uniformes, dtype=float)
        figura, eje = plt.subplots(figsize=(8, 5))
        eje.hist(
            valores,
            bins=30,
            density=True,
            alpha=0.7,
            edgecolor="black",
            label="Histograma experimental",
        )
        eje.hlines(
            1.0,
            0.0,
            1.0,
            linestyles="--",
            label="Densidad teórica U(0, 1) = 1",
        )
        eje.set_title("Distribución uniforme U(0, 1)")
        eje.set_xlabel("Valor de U")
        eje.set_ylabel("Densidad")
        eje.set_xlim(0, 1)
        eje.legend()
        eje.grid(alpha=0.2)
        figura.tight_layout()

        ruta = self.carpeta_salida / "histograma_uniforme.png"
        figura.savefig(ruta, dpi=150)
        plt.close(figura)
        return ruta

    def graficar_exponencial(
        self,
        muestra: ArrayLike,
        tasa: float,
    ) -> Path:
        """Guarda el histograma exponencial y su densidad teórica."""
        valores = np.asarray(muestra, dtype=float)
        figura, eje = plt.subplots(figsize=(8, 5))
        eje.hist(
            valores,
            bins=40,
            density=True,
            alpha=0.65,
            edgecolor="black",
            label="Histograma experimental",
        )

        limite_x = float(np.max(valores))
        puntos_x = np.linspace(0.0, limite_x, 500)
        densidad = tasa * np.exp(-tasa * puntos_x)
        eje.plot(puntos_x, densidad, linewidth=2, label="Densidad teórica")

        eje.set_title(f"Distribución exponencial (λ = {tasa:g})")
        eje.set_xlabel("Valor de X")
        eje.set_ylabel("Densidad")
        eje.legend()
        eje.grid(alpha=0.2)
        figura.tight_layout()

        nombre = f"histograma_exponencial_lambda_{tasa:g}".replace(".", "_")
        ruta = self.carpeta_salida / f"{nombre}.png"
        figura.savefig(ruta, dpi=150)
        plt.close(figura)
        return ruta

    def comparar_tasas(
        self,
        muestras: dict[float, ArrayLike],
    ) -> Path:
        """Muestra los histogramas y densidades teóricas para cada lambda."""
        tasas = list(muestras.keys())
        figura, ejes = plt.subplots(
            1,
            len(tasas),
            figsize=(6 * len(tasas), 4.8),
            squeeze=False,
        )

        for eje, tasa in zip(ejes[0], tasas):
            valores = np.asarray(muestras[tasa], dtype=float)
            eje.hist(
                valores,
                bins=40,
                density=True,
                alpha=0.65,
                edgecolor="black",
                label="Histograma experimental",
            )
            limite_x = float(np.max(valores))
            puntos_x = np.linspace(0.0, limite_x, 500)
            densidad = tasa * np.exp(-tasa * puntos_x)
            eje.plot(puntos_x, densidad, linewidth=2, label="Densidad teórica")
            eje.set_title(f"λ = {tasa:g}")
            eje.set_xlabel("Valor de X")
            eje.set_ylabel("Densidad")
            eje.legend()
            eje.grid(alpha=0.2)

        figura.suptitle("Comparación de distribuciones exponenciales para distintos λ")
        figura.tight_layout()
        ruta = self.carpeta_salida / "comparacion_distribuciones_exponenciales.png"
        figura.savefig(ruta, dpi=150)
        plt.close(figura)
        return ruta
