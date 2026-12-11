# Histograma: cuenta cuántos datos caen en cada intervalo (todos los intervalos tienen el mismo ancho).
# Cubre la Actividad 3: es la base de las gráficas y del archivo histogramas_python.csv.


class Histograma:

    # Guarda los bordes de los intervalos, cuántos datos cayeron en cada uno y el total de datos
    def __init__(self, limites, frecuencias, total):
        self.limites = limites                  # intervalos + 1 bordes
        self.frecuencias = frecuencias          # un conteo por intervalo
        self.total = total                      # N
        self.ancho = limites[1] - limites[0]    # todos los intervalos miden lo mismo

    # Devuelve la altura normalizada de cada barra: frecuencia / (total · ancho).
    # Así el área de todas las barras suma 1 y se puede dibujar encima de f(x).
    # En la Poisson cada barra mide 1 de ancho, así que esto es la frecuencia relativa.
    def densidades(self):
        return [f / (self.total * self.ancho) for f in self.frecuencias]


# Cuenta los datos en 'intervalos' partes iguales entre minimo y maximo y devuelve el Histograma
def construir_histograma(datos, intervalos, minimo, maximo):
    ancho = (maximo - minimo) / intervalos
    frecuencias = [0] * intervalos                      # empieza todo en cero
    for x in datos:
        if minimo <= x <= maximo:
            # Cuántos anchos completos hay desde el mínimo hasta x: ese es el número del intervalo.
            # El máximo daría justo 'intervalos', que ya no existe; el min lo mete en el último.
            i = min(int((x - minimo) / ancho), intervalos - 1)
            frecuencias[i] += 1
    limites = [minimo + i * ancho for i in range(intervalos + 1)]
    return Histograma(limites, frecuencias, len(datos))


# Devuelve el histograma de una muestra. Las continuas usan 'intervalos' partes entre el mínimo y el máximo
# de los datos; la Poisson lleva un intervalo de ancho 1 centrado en cada entero (de -0,5 a 0,5, ...).
def histograma_de(muestra, intervalos):
    datos = muestra.datos
    if muestra.distribucion.tipo == "discreta":
        mayor = int(max(datos))                             # el k más grande que salió
        return construir_histograma(datos, mayor + 1, -0.5, mayor + 0.5)
    minimo = min(datos)
    maximo = max(datos)
    # Si todos los datos fueran iguales el ancho sería 0 y se dividiría entre 0
    if maximo == minimo:
        maximo = minimo + 1
    return construir_histograma(datos, intervalos, minimo, maximo)
