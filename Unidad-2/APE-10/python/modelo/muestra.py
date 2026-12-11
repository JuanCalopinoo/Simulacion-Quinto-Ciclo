# Una muestra de una distribución con sus medidas experimentales.
# Cubre la Actividad 1 (generar N datos) y la Actividad 2 (media, varianza, desviación y errores).
import math

from modelo.distribucion import Conteo
from modelo.estadisticas import media, varianza, error_relativo


class Muestra:

    # Genera n datos de la distribución con el generador recibido y calcula sus medidas
    def __init__(self, distribucion, n, generador):
        self.distribucion = distribucion
        self.n = n
        self.conteo = Conteo()                  # aquí se cuentan los intentos de aceptación-rechazo
        # Se llama n veces a muestrear; cada llamada usa los siguientes números del generador
        self.datos = [distribucion.muestrear(generador, self.conteo) for _ in range(n)]
        self.media = media(self.datos)
        self.varianza = varianza(self.datos)
        self.desviacion = math.sqrt(self.varianza)          # la desviación es la raíz de la varianza
        # Qué tan lejos quedó lo experimental de lo teórico, en %
        self.error_media = error_relativo(self.media, distribucion.media_teorica)
        self.error_var = error_relativo(self.varianza, distribucion.varianza_teorica)
        # Eficiencia experimental: aceptados / candidatos · 100.
        # Si no hubo intentos, la distribución no usa aceptación-rechazo y queda None.
        if self.conteo.intentos > 0:
            self.eficiencia = self.conteo.aceptados / self.conteo.intentos * 100
        else:
            self.eficiencia = None
