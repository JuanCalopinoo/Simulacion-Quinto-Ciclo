# Controlador: hace los pasos de la guía en orden y le pasa los resultados a la vista.
# Se lee de arriba hacia abajo como las Actividades 1 a 4; los valores están en modelo/parametros.py.
import os

from modelo import parametros as p
from modelo.convergencia import estudiar
from modelo.distribucion import crear_distribuciones
from modelo.generador_lcg import GeneradorLCG
from modelo.histograma import histograma_de
from modelo.muestra import Muestra
from vista import archivo_csv, graficas
from vista.consola import Consola

# La carpeta resultados/ está en la raíz del proyecto, tres niveles arriba de este archivo
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CARPETA_RESULTADOS = os.path.join(RAIZ, "resultados")


class Controlador:

    # Ejecuta toda la práctica, paso por paso
    def ejecutar(self):
        consola = Consola()

        # 0. Revisar los parámetros: si alguno no sirve, se dice cuál y el programa termina
        problemas = p.validar()
        if problemas:
            for problema in problemas:
                consola.mostrar_mensaje("Parámetro no válido -> " + problema)
            return

        distribuciones = crear_distribuciones()
        consola.mostrar_inicio(p.N, p.SEMILLA, distribuciones, p.INTERVALOS)

        # Actividades 1 y 2: generar N datos de cada distribución y calcular sus medidas.
        # Las dos listas van en el mismo orden que las distribuciones.
        muestras = []
        histogramas = []
        for d in distribuciones:
            # Generador nuevo con la misma semilla para cada distribución: así cada una se puede repetir
            # sola y siempre da los mismos números, sin importar el orden en que se generen
            generador = GeneradorLCG(p.LCG_A, p.LCG_C, p.LCG_M, p.SEMILLA)
            muestra = Muestra(d, p.N, generador)
            muestras.append(muestra)
            histogramas.append(histograma_de(muestra, p.INTERVALOS))
        consola.mostrar_medidas(muestras)
        consola.mostrar_aceptacion(muestras)

        # Actividad 4: cómo cambia el error cuando crece el tamaño de la muestra
        filas = estudiar(distribuciones, p.TAMANOS_CONVERGENCIA, p.REPETICIONES,
                         p.LCG_A, p.LCG_C, p.LCG_M, p.SEMILLA)
        consola.mostrar_convergencia(filas, p.TAMANOS_CONVERGENCIA, p.REPETICIONES)

        # Guardar los tres CSV de Python
        archivo_csv.guardar_medidas(os.path.join(CARPETA_RESULTADOS, "medidas_python.csv"), muestras)
        archivo_csv.guardar_histogramas(os.path.join(CARPETA_RESULTADOS, "histogramas_python.csv"),
                                        muestras, histogramas)
        archivo_csv.guardar_convergencia(os.path.join(CARPETA_RESULTADOS, "convergencia_python.csv"), filas)

        # Actividad 3: una gráfica por distribución, la de tasas de aceptación y la de convergencia
        for i in range(len(muestras)):
            graficas.grafica_distribucion(muestras[i], histogramas[i], graficas.COLORES[i])
        graficas.grafica_aceptacion(muestras)
        graficas.grafica_convergencia(filas, p.TAMANOS_CONVERGENCIA)
        consola.mostrar_mensaje("Gráficas guardadas en la carpeta graficas/.")
        graficas.mostrar()
