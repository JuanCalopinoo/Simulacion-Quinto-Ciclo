"""APE 007 - Estimacion de pi mediante Monte Carlo (Python).
Autor del entregable: Juan Calopino
El generador Park-Miller y el orden de consumo coinciden con Java.
"""

from __future__ import annotations
import argparse
import json
import math
import time

MODULO = 2_147_483_647
MULTIPLICADOR = 16_807
SEMILLA_PREDETERMINADA = 42
MODULO_FIRMA = 1_000_000_007


class ParkMiller:
    """Generador congruencial multiplicativo minimal standard.

    Estado: s_(i+1) = (16807*s_i) mod 2147483647.
    Los valores normalizados se obtienen como s_i / 2147483647.
    """

    def __init__(self, semilla: int) -> None:
        if not (1 <= semilla < MODULO):
            raise ValueError(f"La semilla debe estar entre 1 y {MODULO - 1}.")
        self.estado = semilla

    def siguiente_entero(self) -> int:
        self.estado = (self.estado * MULTIPLICADOR) % MODULO
        return self.estado

    def siguiente_real(self) -> float:
        return self.siguiente_entero() / MODULO


def muestra_control(semilla: int, cantidad: int = 10) -> list[int]:
    """Valores enteros para contrastar que ambos lenguajes usan la misma secuencia."""
    rng = ParkMiller(semilla)
    return [rng.siguiente_entero() for _ in range(cantidad)]


def firma_secuencia(n: int, semilla: int) -> int:
    """Verifica TODOS los 2*N enteros generados, fuera del tiempo medido."""
    rng = ParkMiller(semilla)
    firma = 0
    for _ in range(2 * n):
        firma = (31 * firma + rng.siguiente_entero()) % MODULO_FIRMA
    return firma

def estimar_pi(n: int, semilla: int = SEMILLA_PREDETERMINADA) -> dict:
    """Estimacion de pi por puntos uniformes sobre [0,1]^2.

    Para cada muestra consume EXACTAMENTE dos valores del generador:
    x y luego y. Se mide solo la etapa de simulacion, no el arranque
    del proceso, lectura de argumentos ni escritura de resultados.
    """
    if n <= 0:
        raise ValueError("N debe ser mayor que cero.")
    rng = ParkMiller(semilla)
    dentro = 0
    inicio = time.perf_counter_ns()
    for _ in range(n):
        x = rng.siguiente_real()
        y = rng.siguiente_real()
        if x * x + y * y <= 1.0:
            dentro += 1
    tiempo_ns = time.perf_counter_ns() - inicio
    pi_estimado = 4.0 * dentro / n
    return {
        "lenguaje": "Python",
        "n": n,
        "semilla": semilla,
        "puntos_dentro": dentro,
        "pi_estimado": pi_estimado,
        "error_absoluto": abs(pi_estimado - math.pi),
        "tiempo_segundos": tiempo_ns / 1_000_000_000.0,
        "muestra_control": muestra_control(semilla),
        "firma_secuencia_completa": firma_secuencia(n, semilla),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Estima pi con Monte Carlo y Park-Miller")
    parser.add_argument("--n", type=int, default=1000, help="Cantidad de puntos")
    parser.add_argument("--semilla", type=int, default=SEMILLA_PREDETERMINADA)
    parser.add_argument("--json", action="store_true", help="Salida JSON para el comparador")
    args = parser.parse_args()
    try:
        r = estimar_pi(args.n, args.semilla)
    except ValueError as e:
        parser.error(str(e))
    if args.json:
        print(json.dumps(r, ensure_ascii=False))
    else:
        print("Monte Carlo - Python")
        print(f"N: {r['n']:,} | Semilla: {r['semilla']} | Dentro: {r['puntos_dentro']:,}")
        print(f"Pi estimado: {r['pi_estimado']:.12f}")
        print(f"Error absoluto: {r['error_absoluto']:.12f}")
        print(f"Tiempo de simulacion: {r['tiempo_segundos']:.6f} s")


if __name__ == "__main__":
    main()
