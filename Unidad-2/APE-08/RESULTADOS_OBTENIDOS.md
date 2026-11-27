# Resultados de la ejecución

La ejecución se realizó con 10 000 valores uniformes, semilla 42 y los parámetros λ = 0.5, 1.0 y 2.0.

## Muestra uniforme

| Medida | Resultado experimental |
|---|---:|
| Media | 0.497122 |
| Varianza | 0.083063 |

El histograma presenta valores distribuidos aproximadamente de manera uniforme en el intervalo (0, 1), alrededor de la densidad teórica 1.

## Comparación de las muestras exponenciales

| λ | Media teórica | Media experimental | Error de media (%) | Varianza teórica | Varianza experimental | Error de varianza (%) |
|---:|---:|---:|---:|---:|---:|---:|
| 0.5 | 2.000000 | 1.987719 | 0.614071 | 4.000000 | 4.064723 | 1.618068 |
| 1.0 | 1.000000 | 0.993859 | 0.614071 | 1.000000 | 1.016181 | 1.618068 |
| 2.0 | 0.500000 | 0.496930 | 0.614071 | 0.250000 | 0.254045 | 1.618068 |

Las medias y varianzas experimentales son cercanas a los valores teóricos. Las diferencias son esperables porque se trabaja con una muestra aleatoria finita de 10 000 observaciones.

Al aumentar λ, disminuyen la media y la varianza teóricas. En las gráficas también se observa que la distribución se concentra más cerca de cero y decrece más rápidamente.

## Archivos gráficos

- `resultados/histograma_uniforme.png`: distribución empírica de U(0, 1) y referencia teórica.
- `resultados/histograma_exponencial_lambda_0_5.png`: histograma de X para λ = 0.5 y su densidad teórica.
- `resultados/comparacion_distribuciones_exponenciales.png`: comparación para λ = 0.5, 1.0 y 2.0.

Estos valores corresponden a la semilla 42. Al cambiar la semilla, las cifras experimentales cambiarán ligeramente, mientras que los valores teóricos permanecerán iguales.
