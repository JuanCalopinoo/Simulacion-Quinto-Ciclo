"""Pruebas de equivalencia Python / Java y parametros."""
import json
import math
import subprocess
import sys
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / "python"))
from montecarlo import ParkMiller, estimar_pi, muestra_control


class TestMonteCarlo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        (BASE / "build").mkdir(exist_ok=True)
        subprocess.run(["javac", "-encoding", "UTF-8", "-d", str(BASE / "build"),
                        str(BASE / "java" / "MonteCarloPi.java")], check=True)

    def test_serie_park_miller_publica(self):
        self.assertEqual(muestra_control(1, 5), [16807, 282475249, 1622650073, 984943658, 1144108930])

    def test_entrada_invalida(self):
        with self.assertRaises(ValueError):
            estimar_pi(0)
        with self.assertRaises(ValueError):
            ParkMiller(0)

    def test_puntos_en_rango(self):
        for n in [1000, 10000]:
            r = estimar_pi(n, 42)
            self.assertTrue(0 <= r["puntos_dentro"] <= n)
            self.assertTrue(0 <= r["pi_estimado"] <= 4)
            self.assertAlmostEqual(r["error_absoluto"], abs(r["pi_estimado"] - math.pi))

    def test_igualdad_entre_lenguajes(self):
        for semilla in [1, 42, 123456]:
            for n in [1000, 10000]:
                py = estimar_pi(n, semilla)
                proc = subprocess.run(["java", "-cp", str(BASE / "build"),
                                       "MonteCarloPi", "--n", str(n), "--semilla", str(semilla),
                                       "--json"], check=True, capture_output=True, text=True)
                ja = json.loads(proc.stdout)
                self.assertEqual(py["muestra_control"], ja["muestra_control"])
                self.assertEqual(py["firma_secuencia_completa"], ja["firma_secuencia_completa"])
                self.assertEqual(py["puntos_dentro"], ja["puntos_dentro"])
                self.assertEqual(py["pi_estimado"], ja["pi_estimado"])


if __name__ == "__main__":
    unittest.main()
