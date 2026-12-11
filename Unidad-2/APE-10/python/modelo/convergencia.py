# Efecto del tamaño de la muestra (Actividad 4): para cada tamaño se repite el experimento varias veces,
# cada vez con otra semilla, y se promedia el error relativo de la media y de la varianza.
import math

from modelo.generador_lcg import GeneradorLCG
from modelo.muestra import Muestra

SEPARACION_SEMILLAS = 1000003       # la repetición r usa la semilla + r · 1000003


class FilaConvergencia:
    # Resultado de una distribución con un tamaño n (los errores están en %)
    def __init__(self, distribucion, n, error_media, error_var, esperado):
        self.distribucion = distribucion
        self.n = n
        self.error_media = error_media      # promedio de las repeticiones
        self.error_var = error_var          # promedio de las repeticiones
        self.esperado = esperado            # lo que la teoría dice que debería dar el error de la media


# Devuelve el error relativo de la media que se espera en teoría con n datos, en %
def error_esperado_media(distribucion, n):
    # Con n grande la media muestral es casi normal, con desviación sigma / raíz(n).
    # En una normal, el valor esperado de |error| es raíz(2/π) = 0,7979 veces su desviación.
    if distribucion.media_teorica == 0:
        return float("nan")             # no se puede dividir entre una media 0
    return 0.7979 * distribucion.desviacion_teorica() / math.sqrt(n) / abs(distribucion.media_teorica) * 100


# Devuelve una lista por distribución; cada lista tiene una FilaConvergencia por tamaño
def estudiar(distribuciones, tamanos, repeticiones, a, c, m, semilla):
    filas = []
    for d in distribuciones:
        propias = []
        for n in tamanos:
            suma_media = 0.0
            suma_var = 0.0
            for r in range(repeticiones):
                # Cada repetición necesita otros números: la semilla cambia con r
                generador = GeneradorLCG(a, c, m, semilla + r * SEPARACION_SEMILLAS)
                muestra = Muestra(d, n, generador)
                suma_media += muestra.error_media
                suma_var += muestra.error_var
            # Se guarda el promedio de las repeticiones
            propias.append(FilaConvergencia(d, n, suma_media / repeticiones, suma_var / repeticiones,
                                            error_esperado_media(d, n)))
        filas.append(propias)
    return filas
