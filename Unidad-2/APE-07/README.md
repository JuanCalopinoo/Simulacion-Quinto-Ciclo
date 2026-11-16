# APE 007 - Simulación | Estimación de π por Monte Carlo

**Asignatura:** Simulación · **Unidad 2:** generación de números pseudoaleatorios y variables aleatorias  
**Práctica:** N.º 007 · **Estudiante:** Juan Calopino · **Fecha de guía:** 12 y 13 de noviembre de 2026

## Qué cumple la práctica

- Estimación de π mediante `π ≈ 4 × (puntos dentro / N)`, evaluando si `x² + y² ≤ 1`.
- Experimentos para **N = 1 000, 10 000, 100 000 y 1 000 000**.
- Python y Java independientes, con **misma secuencia** al utilizar el mismo generador, la misma semilla y el mismo orden de consumo.
- Registro de π estimado, error absoluto, tiempo Python y tiempo Java.
- Comparación en CSV y JSON, salida por consola, 4 gráficas PNG y comprobación automática de secuencia.
- Informe en Word editable, análisis de las ocho preguntas, preguntas de control, conclusiones y evidencias.
- Guion para realizar la defensa oral y grabar un video de demostración (el archivo de video debe grabarse realmente; no se incluye uno ficticio).

## Requisitos

- Python 3.10 o superior.
- Java JDK 11 o superior con los comandos `java` y `javac` disponibles.
- `numpy`, `pandas`, `matplotlib` y `python-docx` (solo para generar gráficas e informe). La simulación individual en Python funciona con la biblioteca estándar.

## Ejecutar todo en Windows (PowerShell)

Desde la carpeta descomprimida:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe ejecutar_practica.py
.\.venv\Scripts\python.exe generar_informe.py
.\.venv\Scripts\python.exe -m unittest discover -s pruebas -v
```

Si `py` no existe, use `python`; verifique `java -version` y `javac -version`.

## Ejecutar todo en Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python ejecutar_practica.py
python generar_informe.py
python -m unittest discover -s pruebas -v
```

## Ejecutar Python y Java por separado

```bash
python python/montecarlo.py --n 10000 --semilla 42
javac -encoding UTF-8 -d build java/MonteCarloPi.java
java -cp build MonteCarloPi --n 10000 --semilla 42
```

También puede cambiar la semilla de toda la comparación:

```bash
python ejecutar_practica.py --semilla 12345
```

`generar_informe.py` vuelve a construir el Word con los resultados CSV más recientes.

## Archivos importantes

| Ruta | Descripción |
|---|---|
| `python/montecarlo.py` | Implementación Python y generador Park–Miller. |
| `java/MonteCarloPi.java` | Implementación Java equivalente. |
| `ejecutar_practica.py` | Compila, ejecuta, compara, valida secuencias y genera resultados. |
| `python/generar_graficas.py` | Generación de 4 gráficos con NumPy, Matplotlib y Pandas. |
| `generar_informe.py` | Informe Word actualizado automáticamente a partir del CSV. |
| `datos/resultados_comparados.csv` | Tabla de la guía con datos de la ejecución. |
| `datos/resultados_comparados.json` | Resultados detallados, semilla y fecha de ejecución. |
| `datos/validacion_secuencia.json` | Primeros diez valores, firma de **todos** los 2N números en ambos lenguajes. |
| `datos/salida_consola.txt` | Salida de la ejecución de referencia. |
| `graficas/*.png` | Puntos, π estimado, errores y tiempos. |
| `documentacion/INFORME_APE07_Monte_Carlo.docx` | Informe editable con datos y análisis. |
| `documentacion/GUIA_DEFENSA_Y_VIDEO.md` | Explicación del código, defensa y video. |
| `pruebas/test_montecarlo.py` | Pruebas automáticas de validez y equivalencia. |

## Fundamento y decisión sobre la secuencia aleatoria

Se usa el generador determinista **Park–Miller** con `a = 16807` y `m = 2147483647`, y semilla configurable (por defecto 42):

`estado_siguiente = (16807 × estado_actual) mod 2147483647`

El número uniforme se obtiene dividiendo el estado entre `2147483647`; cada punto requiere **dos** estados sucesivos (x, y). Por ello, ambas implementaciones calculan exactamente los mismos puntos y valores de π. Los programas también calculan fuera del cronómetro una firma modular de toda la secuencia de 2N valores para comprobar que no solo los resultados finales, sino los números utilizados, coinciden.

**Cronometraje:** el tiempo corresponde a la simulación de puntos y el conteo dentro del círculo, **no** incluye compilación, arranque del proceso, cálculo de la firma, generación de gráficos, ni exportación. Se mide con `perf_counter_ns` en Python y `System.nanoTime` en Java. Los tiempos varían entre equipos y ejecuciones; las cifras incluidas son mediciones reales de una ejecución de referencia, no garantías de rendimiento.

## Importante: discrepancia de la rúbrica

En el apartado de evaluación de la guía figura «Implementación correcta del modelo M/M/1», pero **todo el objetivo, procedimiento y resultados esperados corresponden a estimar π con Monte Carlo**, no a simular un sistema de colas M/M/1. Se implementa el problema desarrollado en el cuerpo de la guía, sin introducir un modelo M/M/1 ajeno a los objetivos. Se recomienda consultar esta inconsistencia con el docente si la rúbrica se aplica literalmente.

## Video y evidencias

**No se proporciona un video grabado:** debe hacerse la demostración real en el propio equipo; utilice `documentacion/GUIA_DEFENSA_Y_VIDEO.md` para el guion. El informe, resultados CSV/JSON, pruebas y gráficas sí se incluyen como evidencias técnicas listas para presentar.
