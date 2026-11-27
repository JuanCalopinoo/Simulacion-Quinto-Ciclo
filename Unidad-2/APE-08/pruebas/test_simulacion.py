"""Pruebas básicas de la generación y la Transformada Inversa."""

import unittest

import numpy as np

from simulacion.analisis_estadistico import AnalizadorEstadistico
from simulacion.generador_aleatorio import GeneradorAleatorio
from simulacion.transformada_inversa import TransformadaInversa


class PruebasPractica(unittest.TestCase):
    def test_generador_entrega_cantidad_y_rango_correctos(self) -> None:
        generador = GeneradorAleatorio(semilla=10)
        valores = generador.generar_uniformes(10_000)
        self.assertEqual(len(valores), 10_000)
        self.assertTrue(np.all(valores > 0.0))
        self.assertTrue(np.all(valores < 1.0))

    def test_transformada_inversa_con_valor_conocido(self) -> None:
        uniforme = np.array([0.5])
        resultado = TransformadaInversa.generar_exponenciales(uniforme, 0.5)
        esperado = -np.log(1.0 - 0.5) / 0.5
        self.assertAlmostEqual(float(resultado[0]), float(esperado), places=12)

    def test_lambda_debe_ser_positivo(self) -> None:
        with self.assertRaises(ValueError):
            TransformadaInversa.generar_exponenciales(np.array([0.5]), 0.0)

    def test_uniformes_deben_estar_en_intervalo_abierto(self) -> None:
        with self.assertRaises(ValueError):
            TransformadaInversa.generar_exponenciales(np.array([0.0, 0.5]), 1.0)
        with self.assertRaises(ValueError):
            TransformadaInversa.generar_exponenciales(np.array([0.5, 1.0]), 1.0)

    def test_medidas_teoricas_de_exponencial(self) -> None:
        muestra = np.array([0.1, 0.2, 0.3])
        resultado = AnalizadorEstadistico.analizar_exponencial(muestra, 2.0)
        self.assertEqual(resultado["media_teorica"], 0.5)
        self.assertEqual(resultado["varianza_teorica"], 0.25)


if __name__ == "__main__":
    unittest.main()
