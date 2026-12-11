# Medidas estadísticas de una lista de datos y el error frente al valor teórico.
# Cubre la Actividad 2 (media y varianza experimentales) y la Actividad 4 (comparar con lo teórico).


# Devuelve la media: la suma de los datos dividida entre cuántos son
def media(datos):
    return sum(datos) / len(datos)


# Devuelve la varianza poblacional: el promedio de (x - media)², dividiendo entre N y no entre N - 1
def varianza(datos):
    m = media(datos)                                    # primero la media, una sola vez
    return sum((x - m) ** 2 for x in datos) / len(datos)


# Devuelve el error relativo en %: |experimental - teórico| / |teórico| · 100
def error_relativo(experimental, teorico):
    # Si el teórico es 0 no se puede dividir: se deja la diferencia absoluta, también por 100
    if teorico == 0:
        return abs(experimental - teorico) * 100
    return abs(experimental - teorico) / abs(teorico) * 100
