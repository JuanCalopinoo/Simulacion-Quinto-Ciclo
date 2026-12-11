# Práctica 10: Análisis y generación computacional de distribuciones de probabilidad

Simulación, ciclo 5 (Carrera de Computación, UNL). Docente: José O. Guamán Q.

Se generan 10 000 valores de cada una de nueve distribuciones (Uniforme, Beta, Erlang, Triangular,
Exponencial, Gamma, Poisson, Johnson SU y Normal) a partir de un generador congruencial lineal propio
con semilla fija 12345. Para cada una se calculan media, varianza y desviación estándar, se comparan con
los valores teóricos, se grafica el histograma con su densidad (o masa) teórica y se registra la tasa de
aceptación de las que usan aceptación-rechazo. También se estudia cómo baja el error al crecer la muestra.
Todo el programa está hecho en Python.

## Cómo se ejecuta

Se necesita Python 3.8 o posterior y Matplotlib:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Desde la raíz del proyecto:

```bash
python3 python/main.py
```

Los resultados se guardan en `resultados/` y `graficas/`. Al final el programa abre las 11 gráficas en
pantalla y termina al cerrarlas.

## Dónde están los parámetros

Todo lo que se puede cambiar está en un solo archivo: `python/modelo/parametros.py`.

Ahí están `N`, `SEMILLA`, `INTERVALOS`, las constantes del generador (`LCG_A`, `LCG_C`, `LCG_M`) y los
parámetros de las nueve distribuciones con su justificación, además de los valores del estudio del
tamaño de la muestra (`TAMANOS_CONVERGENCIA`, `REPETICIONES`).

Antes de empezar, el programa revisa los valores (`validar()`). Si alguno no sirve, dice cuál y termina.

## Estructura

```text
practica10-distribuciones/
├── README.md
├── .gitignore
├── requirements.txt
├── python/
│   ├── main.py
│   ├── modelo/
│   │   ├── parametros.py       todos los valores configurables y su validación
│   │   ├── generador_lcg.py    generador congruencial lineal
│   │   ├── distribucion.py     las nueve distribuciones: generación, densidad y valores teóricos
│   │   ├── muestra.py          genera N valores y calcula sus medidas
│   │   ├── estadisticas.py     media, varianza y error relativo
│   │   ├── histograma.py       conteo por intervalos
│   │   └── convergencia.py     efecto del tamaño de la muestra
│   ├── vista/
│   │   ├── consola.py          tablas en la terminal
│   │   ├── archivo_csv.py      archivos CSV
│   │   └── graficas.py         gráficas
│   └── controlador/
│       └── controlador.py      los pasos de la guía, en orden
├── resultados/
└── graficas/
```

El flujo es `main → controlador → modelo → vista`.

## Cómo se genera cada distribución

U es un número uniforme entre 0 y 1 que sale del generador congruencial.

| Distribución | Parámetros | Método de generación |
|---|---|---|
| Uniforme | a = 2, b = 6 | directo: a + (b − a)·U |
| Beta | α = 2, β = 5 | aceptación-rechazo, candidato uniforme en (0, 1), M = f(moda) = 2,4576 |
| Erlang | k = 3, tasa = 0,5 | suma de k exponenciales (Transformada Inversa) |
| Triangular | a = 1, c = 3, b = 8 | aceptación-rechazo, candidato uniforme en (a, b), M = 2 |
| Exponencial | tasa = 0,2 | Transformada Inversa: −ln(1 − U)/tasa |
| Gamma | forma = 2,5, escala = 2 | aceptación-rechazo, candidato exponencial con media = forma, M = 1,6587 |
| Poisson | λ = 4 | Transformada Inversa discreta (búsqueda secuencial) |
| Johnson SU | γ = −1, δ = 2, ξ = 0, λ = 1 | X = ξ + λ·sinh((Z − γ)/δ), con Z normal estándar |
| Normal | μ = 50, σ = 10 | aceptación-rechazo para \|Z\| (candidato exponencial, M = √(2e/π)) y X = μ + σ·Z |

La guía menciona una eficiencia teórica del 50 %: es la de la Triangular (M = 2). Cada una de las otras
tiene su propio 1/M. El Johnson SU usa la misma normal que la Normal, por eso sus tasas son iguales.

## Archivos que se generan

| Archivo | Contenido |
|---|---|
| `resultados/medidas_python.csv` | n, candidatos, aceptados, media, varianza y desviación de cada distribución |
| `resultados/histogramas_python.csv` | límites y frecuencia de cada intervalo de cada histograma |
| `resultados/convergencia_python.csv` | error promedio de la media y de la varianza para N = 100, 500, 1000, 5000 y 10 000 (30 repeticiones), y el error esperado de la media |
| `graficas/distribucion_<nombre>.png` (9) | histograma normalizado (frecuencia relativa en la Poisson), densidad o masa teórica y las medias teórica y experimental |
| `graficas/tasas_aceptacion.png` | eficiencia experimental frente a la teórica 1/M, con la referencia del 50 % |
| `graficas/convergencia_tamano.png` | error relativo frente al tamaño de la muestra, en escala logarítmica |

## Observaciones

- Cada distribución empieza con un generador nuevo y la misma semilla, así que cada una se puede repetir
  sola y da los mismos números sin importar el orden en que se generen.
- La varianza es la poblacional (se divide entre N).
- En el estudio de convergencia, la repetición r usa la semilla + r · 1 000 003. El error esperado de la
  media se calcula con 0,7979·σ/√N (0,7979 = √(2/π)), una aproximación válida para N grande.
