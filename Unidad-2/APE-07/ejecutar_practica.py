"""Ejecuta toda la APE 007 y verifica resultados Python/Java.

Uso: python ejecutar_practica.py [--semilla 42]
Requisitos: Python 3.10+, JDK 11+, numpy, pandas, matplotlib.
"""
from __future__ import annotations
import argparse
import csv
import json
import math
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
TAMANOS = (1_000, 10_000, 100_000, 1_000_000)


def ejecutar(comando: list[str]) -> dict:
    salida = subprocess.run(comando, text=True, capture_output=True, cwd=RAIZ, check=True)
    try:
        return json.loads(salida.stdout.strip())
    except json.JSONDecodeError as err:
        raise RuntimeError(f"Salida no es JSON: {comando}\n{salida.stdout}\n{salida.stderr}") from err


def main() -> None:
    parser = argparse.ArgumentParser(description="Comparar Monte Carlo π en Python y Java")
    parser.add_argument("--semilla", type=int, default=42, help="Entero entre 1 y 2147483646")
    parser.add_argument("--sin-graficas", action="store_true", help="Ejecutar sin NumPy/Pandas/Matplotlib")
    args = parser.parse_args()
    if not 1 <= args.semilla < 2_147_483_647:
        parser.error("La semilla debe estar entre 1 y 2147483646.")
    if not shutil.which("javac") or not shutil.which("java"):
        parser.error("Se requiere JDK con javac y java en PATH.")

    (RAIZ / "build").mkdir(exist_ok=True)
    (RAIZ / "datos").mkdir(exist_ok=True)
    (RAIZ / "graficas").mkdir(exist_ok=True)
    subprocess.run(["javac", "-encoding", "UTF-8", "-d", str(RAIZ / "build"),
                    str(RAIZ / "java" / "MonteCarloPi.java")], check=True)

    filas = []
    verificaciones = []
    for n in TAMANOS:
        rp = ejecutar([sys.executable, str(RAIZ / "python" / "montecarlo.py"),
                       "--n", str(n), "--semilla", str(args.semilla), "--json"])
        rj = ejecutar(["java", "-cp", str(RAIZ / "build"), "MonteCarloPi",
                       "--n", str(n), "--semilla", str(args.semilla), "--json"])
        iguales = (rp["muestra_control"] == rj["muestra_control"] and
                   rp["puntos_dentro"] == rj["puntos_dentro"] and
                   rp["firma_secuencia_completa"] == rj["firma_secuencia_completa"] and
                   rp["pi_estimado"] == rj["pi_estimado"] and
                   rp["error_absoluto"] == rj["error_absoluto"])
        if not iguales:
            raise AssertionError(f"Diferencia de secuencia o estimacion en N={n}: {rp} vs {rj}")
        filas.append({
            "N": n, "semilla": args.semilla,
            "puntos_dentro": rp["puntos_dentro"],
            "pi_python": rp["pi_estimado"],
            "pi_java": rj["pi_estimado"],
            "error_absoluto": rp["error_absoluto"],
            "tiempo_python_s": rp["tiempo_segundos"],
            "tiempo_java_s": rj["tiempo_segundos"],
            "coinciden_resultados": iguales,
        })
        verificaciones.append({"N": n, "secuencia_control_python": rp["muestra_control"],
                                "secuencia_control_java": rj["muestra_control"],
                                "firma_secuencia_completa_python": rp["firma_secuencia_completa"],
                                "firma_secuencia_completa_java": rj["firma_secuencia_completa"],
                                "puntos_dentro_iguales": True, "pi_igual": True,
                                "semilla": args.semilla})

    csv_path = RAIZ / "datos" / "resultados_comparados.csv"
    with csv_path.open("w", newline="", encoding="utf-8-sig") as fh:
        escritor = csv.DictWriter(fh, fieldnames=list(filas[0]))
        escritor.writeheader()
        escritor.writerows(filas)
    with (RAIZ / "datos" / "resultados_comparados.json").open("w", encoding="utf-8") as fh:
        json.dump({"semilla": args.semilla, "pi_real": math.pi,
                   "fecha_utc": datetime.now(timezone.utc).isoformat(),
                   "nota_tiempos": "Medicion interna del calculo, solo esta ejecucion; no incluye arranque ni carga de dependencias.",
                   "filas": filas}, fh, ensure_ascii=False, indent=2)
    with (RAIZ / "datos" / "validacion_secuencia.json").open("w", encoding="utf-8") as fh:
        json.dump({"generador": "Park-Miller", "a": 16807, "m": 2147483647,
                   "valida_para_n": [v["N"] for v in verificaciones],
                   "pruebas": verificaciones}, fh, ensure_ascii=False, indent=2)

    lineas = ["APE 007 | MONTE CARLO | estimacion de pi | semilla = " + str(args.semilla),
              "Medicion: tiempo interno de la simulacion (segundos); ejecutar varias veces si se requiere estabilidad.",
              "", f"{'N':>10} {'PI EST.':>13} {'ERROR ABS.':>13} {'PYTHON (s)':>14} {'JAVA (s)':>12} {'IGUALES':>9}", "-" * 83]
    for r in filas:
        lineas.append(f"{r['N']:>10,d} {r['pi_python']:>13.9f} {r['error_absoluto']:>13.9f} {r['tiempo_python_s']:>14.6f} {r['tiempo_java_s']:>12.6f} {'SI':>9}")
    lineas += ["", "Control de reproducibilidad: primeros 10 enteros, firma de toda la secuencia y puntos dentro coinciden.",
               "Todos los tamanos: " + ", ".join(str(n) for n in TAMANOS)]
    texto = "\n".join(lineas) + "\n"
    print(texto)
    (RAIZ / "datos" / "salida_consola.txt").write_text(texto, encoding="utf-8")

    if not args.sin_graficas:
        sys.path.insert(0, str(RAIZ / "python"))
        from generar_graficas import graficar
        graficar(csv_path, RAIZ / "graficas", args.semilla)
        print("Graficas generadas en graficas/ (4 PNG).")
    print("Resultados y validacion guardados en datos/.")


if __name__ == "__main__":
    main()
