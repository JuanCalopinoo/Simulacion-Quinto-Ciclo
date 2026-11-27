"""Coordinación de los pasos de la práctica."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from .analisis_estadistico import AnalizadorEstadistico
from .generador_aleatorio import GeneradorAleatorio
from .transformada_inversa import TransformadaInversa
from .visualizacion import VisualizadorResultados


class SimulacionTransformadaInversa:
    """Ejecuta la práctica completa de generación y análisis de muestras."""

    def __init__(
        self,
        cantidad: int = 10_000,
        tasas: tuple[float, ...] = (0.5, 1.0, 2.0),
        semilla: int | None = 42,
        carpeta_datos: str | Path = "../datos",
        carpeta_graficas: str | Path = "../graficas",
    ) -> None:
        if cantidad <= 0:
            raise ValueError("La cantidad de datos debe ser mayor que cero.")
        if not tasas:
            raise ValueError("Debe proporcionarse al menos un valor de lambda.")
        if any(tasa <= 0 for tasa in tasas):
            raise ValueError("Todos los valores de lambda deben ser mayores que cero.")

        self.cantidad = cantidad
        self.tasas = tasas
        self.generador = GeneradorAleatorio(semilla)
        self.carpeta_datos = Path(carpeta_datos)
        self.carpeta_graficas = Path(carpeta_graficas)
        self.carpeta_datos.mkdir(parents=True, exist_ok=True)
        self.carpeta_graficas.mkdir(parents=True, exist_ok=True)
        self.visualizador = VisualizadorResultados(self.carpeta_graficas)

    def ejecutar(self) -> dict[str, object]:
        """Ejecuta los algoritmos y guarda muestras, tablas y gráficas."""
        # Paso 1: generar los 10 000 números uniformes.
        uniformes = self.generador.generar_uniformes(self.cantidad)
        estadisticas_uniformes = AnalizadorEstadistico.analizar_uniformes(uniformes)

        # Paso 2: aplicar la Transformada Inversa para cada tasa.
        # Se reutiliza la misma muestra U para comparar los distintos lambda.
        muestras_exponenciales = {
            tasa: TransformadaInversa.generar_exponenciales(uniformes, tasa)
            for tasa in self.tasas
        }

        # Paso 3: construir la tabla de medidas teóricas y experimentales.
        tabla = AnalizadorEstadistico.crear_tabla_comparativa(muestras_exponenciales)

        # Guardar las muestras generadas en un CSV.
        datos = {"U_uniforme": uniformes}
        for tasa, muestra in muestras_exponenciales.items():
            nombre_columna = f"X_lambda_{tasa:g}".replace(".", "_")
            datos[nombre_columna] = muestra
        pd.DataFrame(datos).to_csv(
            self.carpeta_datos / "muestras_generadas.csv",
            index=False,
        )

        # Guardar tabla comparativa y medidas de la muestra uniforme.
        tabla.to_csv(
            self.carpeta_datos / "tabla_comparativa.csv",
            index=False,
            float_format="%.6f",
        )
        pd.DataFrame([estadisticas_uniformes]).to_csv(
            self.carpeta_datos / "estadisticas_uniformes.csv",
            index=False,
            float_format="%.6f",
        )

        # Paso 4: generar histogramas y comparación gráfica.
        self.visualizador.graficar_uniformes(uniformes)
        self.visualizador.graficar_exponencial(
            muestras_exponenciales[self.tasas[0]],
            self.tasas[0],
        )
        self.visualizador.comparar_tasas(muestras_exponenciales)

        return {
            "uniformes": uniformes,
            "estadisticas_uniformes": estadisticas_uniformes,
            "muestras_exponenciales": muestras_exponenciales,
            "tabla_comparativa": tabla,
            "carpeta_datos": self.carpeta_datos,
            "carpeta_graficas": self.carpeta_graficas,
        }
