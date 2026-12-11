# Gráficas de la práctica (Actividad 3, y la Actividad 4 en la gráfica de convergencia).
# Cada gráfica se guarda como PNG en la carpeta graficas/ y al final se muestran todas en pantalla.
import os

import matplotlib.pyplot as plt

# La carpeta graficas/ está en la raíz del proyecto, tres niveles arriba de este archivo
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CARPETA = os.path.join(RAIZ, "graficas")
# Un color por distribución, en el mismo orden de la lista de distribuciones
COLORES = ["tab:blue", "tab:orange", "tab:green", "tab:red", "tab:purple", "tab:brown", "tab:pink",
           "tab:olive", "tab:cyan"]


# Ajusta los márgenes y guarda la figura como PNG en graficas/
def guardar(figura, nombre):
    figura.tight_layout()
    os.makedirs(CARPETA, exist_ok=True)
    figura.savefig(os.path.join(CARPETA, nombre), dpi=150)


# Dibuja el histograma de una muestra con la curva teórica y las líneas de la media teórica y experimental
def grafica_distribucion(muestra, histograma, color):
    d = muestra.distribucion
    figura, eje = plt.subplots(figsize=(8, 4.8))
    if d.tipo == "discreta":
        # Poisson: una barra por cada k, y los puntos de P(X = k) unidos con línea
        centros = [(histograma.limites[i] + histograma.limites[i + 1]) / 2
                   for i in range(len(histograma.frecuencias))]
        eje.bar(centros, histograma.densidades(), width=0.8, color=color, alpha=0.7, edgecolor="white",
                label="Frecuencia relativa de la muestra")
        eje.plot(centros, [d.densidad(k) for k in centros], "o-", color="black", markersize=5, linewidth=1.2,
                 label="Función de masa teórica P(X = k)")
        eje.set_ylabel("Probabilidad")
    else:
        # Continuas: barras pegadas (cada una empieza en su borde izquierdo) y la curva f(x)
        eje.bar(histograma.limites[:-1], histograma.densidades(), width=histograma.ancho, align="edge",
                color=color, alpha=0.7, edgecolor="white", label="Histograma normalizado de la muestra")
        minimo = histograma.limites[0]
        maximo = histograma.limites[-1]
        margen = (maximo - minimo) * 0.03                  # un poquito de espacio a cada lado
        puntos = 400                                       # la curva se dibuja con 401 puntos
        xs = [minimo - margen + (maximo - minimo + 2 * margen) * i / puntos for i in range(puntos + 1)]
        eje.plot(xs, [d.densidad(x) for x in xs], color="black", linewidth=2, label="Densidad teórica f(x)")
        eje.set_ylabel("Densidad")
    eje.axvline(d.media_teorica, color="red", linewidth=2, label=f"Media teórica = {d.media_teorica:.4f}")
    eje.axvline(muestra.media, color="blue", linestyle="--", linewidth=2,
                label=f"Media experimental = {muestra.media:.4f}")
    eje.set_xlabel("x")
    eje.set_title(f"{d.nombre} ({d.parametros}), N = {muestra.n}")
    eje.grid(True, alpha=0.4)
    eje.legend(fontsize=8)
    guardar(figura, f"distribucion_{d.clave}.png")


# Dibuja barras de eficiencia teórica (1/M) y experimental de las distribuciones con aceptación-rechazo
def grafica_aceptacion(muestras):
    con_rechazo = [m for m in muestras if m.eficiencia is not None]
    figura, eje = plt.subplots(figsize=(8, 4.8))
    posiciones = list(range(len(con_rechazo)))
    ancho = 0.36
    # La barra teórica va a la izquierda de cada posición y la experimental a la derecha
    barras_t = eje.bar([x - ancho / 2 for x in posiciones],
                       [m.distribucion.eficiencia_teorica for m in con_rechazo],
                       ancho, color="tab:gray", label="Teórica (1/M)")
    barras_e = eje.bar([x + ancho / 2 for x in posiciones], [m.eficiencia for m in con_rechazo], ancho,
                       color="tab:blue", label="Experimental")
    # Se escribe el valor encima de cada barra
    for barra in list(barras_t) + list(barras_e):
        eje.text(barra.get_x() + barra.get_width() / 2, barra.get_height() + 1, f"{barra.get_height():.1f}",
                 ha="center", fontsize=8)
    eje.axhline(50, color="red", linestyle="--", linewidth=1.3,
                label="50 % (valor de referencia de la ficha)")
    eje.set_xticks(posiciones)
    eje.set_xticklabels([m.distribucion.nombre for m in con_rechazo])
    eje.set_ylim(0, 100)
    eje.set_ylabel("Eficiencia (%)")
    eje.set_title("Tasa de aceptación: experimental frente a teórica")
    eje.grid(True, axis="y", alpha=0.4)
    eje.legend(fontsize=8, loc="upper left")
    guardar(figura, "tasas_aceptacion.png")


# Dibuja el error de la media (izquierda) y de la varianza (derecha) contra N, en escala logarítmica
def grafica_convergencia(filas, tamanos):
    figura, ejes = plt.subplots(1, 2, figsize=(13, 5.2))
    for i, propias in enumerate(filas):                    # una lista de filas por distribución
        nombre = propias[0].distribucion.nombre
        color = COLORES[i]
        ejes[0].plot(tamanos, [f.error_media for f in propias], "o-", color=color, linewidth=1.5,
                     label=nombre)
        ejes[0].plot(tamanos, [f.esperado for f in propias], ":", color=color, linewidth=1.2)   # teoría
        ejes[1].plot(tamanos, [f.error_var for f in propias], "o-", color=color, linewidth=1.5, label=nombre)
    ejes[0].set_title("Error relativo de la media\n(línea punteada: error esperado por la teoría)")
    ejes[1].set_title("Error relativo de la varianza")
    for eje in ejes:
        eje.set_xscale("log")
        eje.set_yscale("log")
        eje.set_xlabel("Tamaño de la muestra N (escala logarítmica)")
        eje.set_ylabel("Error relativo promedio (%)")
        eje.grid(True, which="both", alpha=0.4)
    ejes[1].legend(fontsize=8, ncol=2)
    guardar(figura, "convergencia_tamano.png")


# Abre en pantalla todas las figuras dibujadas; el programa termina cuando se cierran
def mostrar():
    plt.show()
