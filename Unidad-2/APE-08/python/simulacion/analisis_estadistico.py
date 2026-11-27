"""Cálculo de medidas experimentales, teóricas y errores porcentuales."""

from __future__ import annotations

import numpy as np
import pandas as pd
from numpy.typing import ArrayLike


class AnalizadorEstadistico:
    """Compara las medidas de una muestra exponencial con sus valores teóricos."""

    @staticmethod
    def analizar_uniformes(uniformes: ArrayLike) -> dict[str, float]:
        """Calcula media y varianza experimentales de la muestra uniforme."""
        valores = np.asarray(uniformes, dtype=float)
        if valores.size == 0:
            raise ValueError("La muestra uniforme no puede estar vacía.")

        return {
            "media_experimental": float(np.mean(valores)),
            "varianza_experimental": float(np.var(valores, ddof=0)),
        }

    @staticmethod
    def _error_porcentual(experimental: float, teorico: float) -> float:
        """Calcula el error relativo porcentual respecto al valor teórico."""
        return abs(experimental - teorico) / abs(teorico) * 100.0

    @classmethod
    def analizar_exponencial(
        cls,
        muestra: ArrayLike,
        tasa: float,
    ) -> dict[str, float]:
        """Calcula estadísticas experimentales y teóricas de una exponencial."""
        if not np.isfinite(tasa) or tasa <= 0:
            raise ValueError("El parámetro lambda debe ser un número mayor que cero.")

        valores = np.asarray(muestra, dtype=float)
        if valores.size == 0:
            raise ValueError("La muestra exponencial no puede estar vacía.")

        media_experimental = float(np.mean(valores))
        # ddof=0: varianza empírica calculada dividiendo para N.
        varianza_experimental = float(np.var(valores, ddof=0))
        media_teorica = 1.0 / tasa
        varianza_teorica = 1.0 / (tasa**2)

        return {
            "lambda": float(tasa),
            "media_teorica": media_teorica,
            "media_experimental": media_experimental,
            "error_media_porcentual": cls._error_porcentual(
                media_experimental, media_teorica
            ),
            "varianza_teorica": varianza_teorica,
            "varianza_experimental": varianza_experimental,
            "error_varianza_porcentual": cls._error_porcentual(
                varianza_experimental, varianza_teorica
            ),
        }

    @classmethod
    def crear_tabla_comparativa(
        cls,
        muestras: dict[float, ArrayLike],
    ) -> pd.DataFrame:
        """Construye la tabla de comparación para todos los valores de lambda."""
        filas = [
            cls.analizar_exponencial(muestra, tasa)
            for tasa, muestra in muestras.items()
        ]
        tabla = pd.DataFrame(filas)
        return tabla[
            [
                "lambda",
                "media_teorica",
                "media_experimental",
                "error_media_porcentual",
                "varianza_teorica",
                "varianza_experimental",
                "error_varianza_porcentual",
            ]
        ]
