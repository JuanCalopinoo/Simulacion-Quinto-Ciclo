# Todo lo que el programa Python escribe en la terminal.
# Muestra las tablas de las Actividades 1, 2 y 4.


class Consola:

    # Imprime el título, los valores generales y cómo se genera cada distribución
    def mostrar_inicio(self, n, semilla, distribuciones, intervalos):
        print("=== Análisis y generación de distribuciones de probabilidad (Python) ===")
        print(f"Muestras por distribución = {n}   Semilla = {semilla}   "
              f"Intervalos del histograma = {intervalos}")
        print("Parámetros y método de generación:")
        for d in distribuciones:
            print(f"  {d.nombre:<12}{d.parametros:<36}{d.metodo}")
        print()

    # Imprime la tabla de medias, varianzas y desviaciones teóricas y experimentales, con los errores
    def mostrar_medidas(self, muestras):
        print("Medidas estadísticas (T = teórica, E = experimental):")
        print(f"{'Distribución':<13}{'Media T':>10}{'Media E':>10}{'Var. T':>10}{'Var. E':>10}"
              f"{'Desv. T':>10}{'Desv. E':>10}{'Err. media':>12}{'Err. var.':>11}")
        for m in muestras:
            d = m.distribucion
            print(f"{d.nombre:<13}{d.media_teorica:>10.4f}{m.media:>10.4f}{d.varianza_teorica:>10.4f}"
                  f"{m.varianza:>10.4f}{d.desviacion_teorica():>10.4f}{m.desviacion:>10.4f}"
                  f"{m.error_media:>11.3f}%{m.error_var:>10.3f}%")
        print()

    # Imprime la eficiencia de las distribuciones que usan aceptación-rechazo (las demás se saltan)
    def mostrar_aceptacion(self, muestras):
        print("Tasas de aceptación (distribuciones que usan aceptación-rechazo):")
        print(f"{'Distribución':<13}{'Candidatos':>11}{'Aceptados':>11}{'Eficiencia %':>14}{'Teórica %':>11}"
              f"{'Diferencia':>12}")
        for m in muestras:
            if m.eficiencia is None:
                continue
            teorica = m.distribucion.eficiencia_teorica
            print(f"{m.distribucion.nombre:<13}{m.conteo.intentos:>11}{m.conteo.aceptados:>11}"
                  f"{m.eficiencia:>14.2f}{teorica:>11.2f}{m.eficiencia - teorica:>+12.2f}")
        print("(El Johnson usa la misma normal que la distribución Normal; "
              "las demás distribuciones no rechazan.)")
        print()

    # Imprime el error promedio de la media y de la varianza para cada tamaño de muestra
    def mostrar_convergencia(self, filas, tamanos, repeticiones):
        print(f"Error relativo promedio de la media (%) de {repeticiones} repeticiones, "
              f"según el tamaño de la muestra:")
        print(f"{'Distribución':<13}" + "".join(f"{'N = ' + str(n):>12}" for n in tamanos))
        for propias in filas:                       # una lista de filas por distribución
            nombre = propias[0].distribucion.nombre
            print(f"{nombre:<13}" + "".join(f"{f.error_media:>12.3f}" for f in propias))
        print("Error relativo promedio de la varianza (%):")
        for propias in filas:
            nombre = propias[0].distribucion.nombre
            print(f"{nombre:<13}" + "".join(f"{f.error_var:>12.3f}" for f in propias))
        print()

    # Imprime un mensaje suelto
    def mostrar_mensaje(self, texto):
        print(texto)
