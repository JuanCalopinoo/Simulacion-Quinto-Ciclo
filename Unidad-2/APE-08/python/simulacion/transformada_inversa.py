"""Aplicación de la Transformada Inversa a la distribución exponencial."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray


class TransformadaInversa:
    """Convierte una muestra U(0, 1) en una muestra exponencial."""

    @staticmethod
    def generar_exponenciales(
        uniformes: ArrayLike,
        tasa: float,
    ) -> NDArray[np.float64]:
        """Aplica X = -ln(1 - U) / tasa a cada número uniforme.

        `tasa` corresponde al parámetro lambda (λ) de la distribución
        exponencial y debe ser estrictamente positivo.
        """
        if not np.isfinite(tasa) or tasa <= 0:
            raise ValueError("El parámetro lambda debe ser un número mayor que cero.")

        valores = np.asarray(uniformes, dtype=float)
        if valores.size == 0:
            raise ValueError("La muestra uniforme no puede estar vacía.")
        if not np.all(np.isfinite(valores)):
            raise ValueError("La muestra uniforme contiene valores no finitos.")
        if np.any(valores <= 0.0) or np.any(valores >= 1.0):
            raise ValueError("Todos los valores U deben estar en el intervalo abierto (0, 1).")

        # log1p(-U) calcula ln(1-U) con buena precisión numérica.
        exponenciales = -np.log1p(-valores) / tasa
        return exponenciales
