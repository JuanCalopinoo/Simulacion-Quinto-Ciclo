# APE-08: Generación de variables aleatorias mediante Transformada Inversa

Implementación en Python de la Práctica N.º 08 de Simulación, siguiendo los procedimientos de la guía.

## Estructura

- `python/`: programa principal y módulos de simulación.
- `datos/`: muestras generadas y tablas estadísticas en formato CSV.
- `graficas/`: histogramas y comparación de las distribuciones.
- `pruebas/`: pruebas automatizadas.
- `requirements.txt`: dependencias de Python.

## Requisitos

- Python 3.10 o superior.
- NumPy, Pandas y Matplotlib.

## Instalación y ejecución (Linux)

Desde la carpeta `APE-08`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cd python
python main.py
```

Los archivos CSV se guardan en `datos/` y las imágenes en `graficas/`, dentro de APE-08.

## Ejecución de pruebas

Desde la carpeta `APE-08/python` y con el entorno virtual activado:

```bash
python -m unittest discover -s ../pruebas -v
```

## Método utilizado

Se utiliza el método de la **Transformada Inversa**. Primero se generan 10 000 números pseudoaleatorios uniformes U(0,1). Después se transforman mediante:

```text
X = -ln(1 - U) / lambda
```

Se experimenta con `lambda = 0.5`, `1.0` y `2.0`. Para cada tasa se comparan las medidas estadísticas experimentales con las teóricas y se generan las gráficas solicitadas.

## Módulos principales

- `python/main.py`: inicia la práctica.
- `python/simulacion/generador_aleatorio.py`: genera la muestra uniforme.
- `python/simulacion/transformada_inversa.py`: aplica la fórmula de Transformada Inversa.
- `python/simulacion/analisis_estadistico.py`: calcula medias, varianzas y errores porcentuales.
- `python/simulacion/visualizacion.py`: construye los histogramas y las curvas teóricas.
- `python/simulacion/experimento.py`: coordina el procedimiento y guarda los resultados en las carpetas correspondientes.
- `pruebas/test_simulacion.py`: verifica funciones principales de la implementación.
