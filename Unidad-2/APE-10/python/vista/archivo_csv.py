# Guarda los resultados en archivos CSV.
# Deja por escrito las Actividades 2, 3 y 4: medidas, histogramas y estudio del tamaño de la muestra.
import os


# Crea la carpeta si no existe y abre el archivo para escribir
def abrir(ruta):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    return open(ruta, "w", encoding="utf-8")


# Guarda una fila por distribución: n, candidatos, aceptados, media, varianza y desviación (12 decimales)
def guardar_medidas(ruta, muestras):
    with abrir(ruta) as archivo:
        archivo.write("distribucion,n,intentos,aceptados,media,varianza,desviacion\n")
        for m in muestras:
            archivo.write(f"{m.distribucion.clave},{m.n},{m.conteo.intentos},{m.conteo.aceptados},"
                          f"{m.media:.12f},{m.varianza:.12f},{m.desviacion:.12f}\n")


# Guarda una fila por intervalo de cada histograma: número, borde inferior, borde superior y frecuencia
def guardar_histogramas(ruta, muestras, histogramas):
    with abrir(ruta) as archivo:
        archivo.write("distribucion,intervalo,limite_inferior,limite_superior,frecuencia\n")
        for m, h in zip(muestras, histogramas):
            for i, frecuencia in enumerate(h.frecuencias):
                archivo.write(f"{m.distribucion.clave},{i + 1},{h.limites[i]:.12f},{h.limites[i + 1]:.12f},"
                              f"{frecuencia}\n")


# Guarda una fila por distribución y tamaño: errores promedio y error esperado (6 decimales)
def guardar_convergencia(ruta, filas):
    with abrir(ruta) as archivo:
        archivo.write("distribucion,n,error_media,error_varianza,error_esperado_media\n")
        for propias in filas:
            for f in propias:
                archivo.write(f"{f.distribucion.clave},{f.n},{f.error_media:.6f},{f.error_var:.6f},"
                              f"{f.esperado:.6f}\n")
