"""Generación de números pseudoaleatorios uniformes."""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray


class GeneradorAleatorio:
    """Genera muestras uniformes U(0, 1) con un generador de NumPy.

    La semilla permite repetir el experimento y obtener los mismos resultados.
    Los valores se mantienen estrictamente dentro del intervalo abierto (0, 1),
    que es el intervalo utilizado en la explicación de la guía.
    """

    def __init__(self, semilla: int | None = 42) -> None:
        self._generador = np.random.default_rng(semilla)

    def generar_uniformes(self, cantidad: int = 10_000) -> NDArray[np.float64]:
        """Devuelve `cantidad` números uniformes comprendidos entre 0 y 1."""
        if cantidad <= 0:
            raise ValueError("La cantidad de números debe ser mayor que cero.")

        uniformes = self._generador.random(cantidad)

        # Evita los extremos por seguridad numérica al aplicar el logaritmo.
        limite_inferior = np.nextafter(0.0, 1.0)
        limite_superior = np.nextafter(1.0, 0.0)
        return np.clip(uniformes, limite_inferior, limite_superior)
