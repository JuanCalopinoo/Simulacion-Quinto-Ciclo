# Aquí están TODOS los valores que se pueden cambiar en el programa Python.
# Cubre la Actividad 1 (parámetros y semilla fija) y la Actividad 5 (para qué sirve cada distribución).

# ---------------------------------------------------------------- Ejecución

N = 10000                   # cuántos números se generan de cada distribución (la guía pide 10 000)
SEMILLA = 12345             # semilla fija: con la misma semilla siempre salen los mismos resultados
INTERVALOS = 40             # en cuántas barras se divide el histograma de las distribuciones continuas

# Estudio del tamaño de la muestra (Actividad 4): para cada tamaño se repite el experimento varias veces
TAMANOS_CONVERGENCIA = [100, 500, 1000, 5000, 10000]
REPETICIONES = 30

# Constantes del generador congruencial: X(n+1) = (LCG_A · X(n) + LCG_C) mod LCG_M
LCG_A = 1664525
LCG_C = 1013904223
LCG_M = 2 ** 32             # 4 294 967 296

# ---------------------------------------------------------------- Las nueve distribuciones

# 1. Uniforme U(a, b): espera aleatoria de 2 a 6 ms antes de reintentar un envío (retroceso aleatorio),
#    donde cualquier valor del intervalo es igual de probable.
UNIFORME_A = 2.0
UNIFORME_B = 6.0

# 2. Beta(alfa, beta): fracción de CPU que usa un proceso (entre 0 y 1). Con alfa = 2 y beta = 5 la mayoría
#    de los procesos usa poco, y pocos usan mucho (forma asimétrica a la derecha, moda en 0,2).
BETA_ALFA = 2.0         # debe ser mayor que 1 (el método de aceptación-rechazo usa la moda)
BETA_BETA = 5.0         # debe ser mayor que 1; alfa + beta no puede pasar de 20

# 3. Erlang(k, tasa): tiempo total de un trabajo que pasa por k = 3 etapas seguidas, cada una con
#    tiempo exponencial de media 2 ms (tasa 0,5 por ms). La media total es k / tasa = 6 ms.
ERLANG_K = 3            # número de etapas (entero, de 1 a 20)
ERLANG_TASA = 0.5

# 4. Triangular(a, c, b): tiempo de respuesta estimado de una aplicación: mínimo 1 s, más probable 3 s
#    y máximo 8 s.
TRIANGULAR_A = 1.0      # mínimo
TRIANGULAR_C = 3.0      # moda (valor más probable)
TRIANGULAR_B = 8.0      # máximo

# 5. Exponencial(tasa): tiempo entre llegadas de solicitudes a un servidor, una cada 5 s en promedio
#    (tasa 0,2 por segundo).
EXPONENCIAL_TASA = 0.2

# 6. Gamma(forma, escala): duración de un proceso con media 5 s y asimetría a la derecha. La forma 2,5 no es
#    entera, así que no es una Erlang.
GAMMA_FORMA = 2.5       # de 1 a 20 (con menos de 1 el método de aceptación-rechazo no sirve)
GAMMA_ESCALA = 2.0

# 7. Poisson(lambda): cantidad de solicitudes que llegan a un servidor en un segundo, 4 en promedio.
POISSON_LAMBDA = 4.0

# 8. Johnson SU(gamma, delta, xi, lambda): tiempo de respuesta con cola larga (de vez en cuando aparecen
#    valores muy altos). X = xi + lambda · sinh((Z - gamma) / delta), con Z normal estándar.
JOHNSON_GAMMA = -1.0
JOHNSON_DELTA = 2.0
JOHNSON_XI = 0.0
JOHNSON_LAMBDA = 1.0

# 9. Normal(mu, sigma): latencia de red de 50 ms con desviación de 10 ms (error de medición simétrico).
NORMAL_MU = 50.0
NORMAL_SIGMA = 10.0


# Dice si el valor es un número entero (True y False también son int en Python, por eso se excluyen)
def es_entero(valor):
    return isinstance(valor, int) and not isinstance(valor, bool)


# Revisa todos los valores de arriba y devuelve la lista de problemas (vacía si todo está bien)
def validar():
    errores = []
    # Más de 2 millones de datos ya ocupa demasiada memoria
    if not (es_entero(N) and 1 <= N <= 2000000):
        errores.append(f"N debe ser un entero entre 1 y 2000000 (ahora es {N!r}).")
    # La semilla es el primer X del generador, así que tiene que estar entre 0 y LCG_M - 1
    if not (es_entero(SEMILLA) and 0 <= SEMILLA < LCG_M):
        errores.append(f"SEMILLA debe ser un entero entre 0 y LCG_M - 1 (ahora es {SEMILLA!r}).")
    if not (es_entero(LCG_A) and LCG_A >= 1):
        errores.append(f"LCG_A debe ser un entero mayor o igual que 1 (ahora es {LCG_A!r}).")
    if not (es_entero(LCG_C) and LCG_C >= 0):
        errores.append(f"LCG_C debe ser un entero mayor o igual que 0 (ahora es {LCG_C!r}).")
    if not (es_entero(LCG_M) and LCG_M >= 2):
        errores.append(f"LCG_M debe ser un entero mayor o igual que 2 (ahora es {LCG_M!r}).")
    if not (es_entero(INTERVALOS) and 1 <= INTERVALOS <= 1000):
        errores.append(f"INTERVALOS debe ser un entero entre 1 y 1000 (ahora es {INTERVALOS!r}).")
    if not (es_entero(REPETICIONES) and REPETICIONES >= 1):
        errores.append(f"REPETICIONES debe ser un entero mayor o igual que 1 (ahora es {REPETICIONES!r}).")
    for tamano in TAMANOS_CONVERGENCIA:
        if not (es_entero(tamano) and 1 <= tamano <= 2000000):
            errores.append(f"Cada tamaño de TAMANOS_CONVERGENCIA debe ser un entero entre 1 y 2000000 "
                           f"(hay un {tamano!r}).")
    # Reglas de las nueve distribuciones.
    # El tope de 20 en Beta, Erlang y Gamma es porque con valores más grandes las potencias y la función
    # gamma dan números enormes.
    if not UNIFORME_A < UNIFORME_B:
        errores.append("Uniforme: se necesita a < b.")
    if not (BETA_ALFA > 1 and BETA_BETA > 1 and BETA_ALFA + BETA_BETA <= 20):
        errores.append("Beta: alfa y beta deben ser mayores que 1 y sumar 20 como máximo.")
    if not (es_entero(ERLANG_K) and 1 <= ERLANG_K <= 20 and ERLANG_TASA > 0):
        errores.append("Erlang: k debe ser un entero entre 1 y 20 y la tasa mayor que 0.")
    if not TRIANGULAR_A < TRIANGULAR_C < TRIANGULAR_B:
        errores.append("Triangular: se necesita a < c < b.")
    if not EXPONENCIAL_TASA > 0:
        errores.append("Exponencial: la tasa debe ser mayor que 0.")
    if not (1 <= GAMMA_FORMA <= 20 and GAMMA_ESCALA > 0):
        errores.append("Gamma: la forma debe estar entre 1 y 20 y la escala ser mayor que 0.")
    # Con lambda mayor que 745, e^(-lambda) se redondea a 0 y la Poisson ya no se puede generar así
    if not 0 < POISSON_LAMBDA <= 500:
        errores.append("Poisson: lambda debe estar entre 0 y 500.")
    if not (JOHNSON_DELTA > 0 and JOHNSON_LAMBDA > 0):
        errores.append("Johnson: delta y lambda deben ser mayores que 0.")
    if not NORMAL_SIGMA > 0:
        errores.append("Normal: sigma debe ser mayor que 0.")
    return errores
