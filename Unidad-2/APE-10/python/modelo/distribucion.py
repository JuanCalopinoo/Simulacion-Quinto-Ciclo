# Las nueve distribuciones: cómo se genera cada una, su densidad (o masa) y sus valores teóricos.
# Cubre la Actividad 1 (generar las muestras) y la parte teórica de la Actividad 2 (media y varianza).
# Todas usan los números uniformes U del generador congruencial (GeneradorLCG).
import math

from modelo import parametros as p


class Conteo:
    # Lleva la cuenta de los candidatos de aceptación-rechazo: cuántos se probaron y cuántos se aceptaron
    def __init__(self):
        self.intentos = 0
        self.aceptados = 0


class Distribucion:
    # Junta en un solo objeto todo lo que se sabe de una distribución (se crea con argumentos por nombre)
    def __init__(self, clave, nombre, tipo, parametros, metodo, muestrear, densidad, media, varianza,
                 eficiencia):
        self.clave = clave                      # nombre corto para archivos: "beta", "gamma", ...
        self.nombre = nombre                    # nombre para mostrar: "Beta", "Johnson SU", ...
        self.tipo = tipo                        # "continua" o "discreta"
        self.parametros = parametros            # texto con los parámetros, para títulos y tablas
        self.metodo = metodo                    # cómo se genera, en palabras
        self.muestrear = muestrear              # función (generador, conteo) que devuelve un valor
        self.densidad = densidad                # f(x) si es continua, P(X = k) si es discreta
        self.media_teorica = media
        self.varianza_teorica = varianza
        self.eficiencia_teorica = eficiencia    # 1/M en %, o None si no usa aceptación-rechazo

    # Devuelve la desviación estándar teórica: la raíz de la varianza
    def desviacion_teorica(self):
        return math.sqrt(self.varianza_teorica)


# ---------------------------------------------------------------- dos ayudas que usan varias distribuciones

# Devuelve un valor de la exponencial de tasa 1 con la Transformada Inversa: X = -ln(1 - U)
def exponencial_estandar(gen):
    # Se usa 1 - U y no U porque U puede salir 0 exactamente y ln(0) no existe.
    # 1 - U está entre 0 y 1 sin llegar a 0, y también es uniforme, así que da lo mismo.
    return -math.log(1 - gen.siguiente())


# Devuelve un valor de la normal estándar Z (media 0, desviación 1) con aceptación-rechazo.
#   Objetivo: |Z|, que vive en x >= 0 con densidad f(x) = raíz(2/π) · e^(-x²/2).
#   Candidato: X exponencial de tasa 1, con densidad g(x) = e^(-x).
#   f(x) / g(x) = raíz(2/π) · e^(x - x²/2) es mayor en x = 1, así que M = raíz(2/π) · e^(1/2) = raíz(2e/π).
#   Regla: se acepta si U <= f(x) / (M · g(x)); al simplificar queda U <= e^(-(x - 1)² / 2).
#   Eficiencia teórica: 1/M = 76,02 %. Al final se le pone signo + o - al azar, mitad y mitad.
def normal_estandar(gen, conteo):
    while True:
        x = exponencial_estandar(gen)                   # candidato X ~ Exp(1)
        u = gen.siguiente()                             # uniforme para decidir
        conteo.intentos += 1
        if u <= math.exp(-(x - 1) * (x - 1) / 2):       # regla simplificada
            conteo.aceptados += 1
            # Un tercer uniforme decide el signo: menor que 0,5 es negativo
            return -x if gen.siguiente() < 0.5 else x


# ---------------------------------------------------------------- las nueve distribuciones

# 1. Uniforme(a, b): todos los valores entre a y b son igual de probables
def crear_uniforme():
    a = p.UNIFORME_A
    b = p.UNIFORME_B

    # f(x) = 1 / (b - a) dentro del intervalo, 0 fuera
    def densidad(x):
        if a <= x <= b:
            return 1 / (b - a)
        return 0.0

    # Método directo: U va de 0 a 1, así que a + (b - a)·U va de a a b
    def muestrear(gen, conteo):
        return a + (b - a) * gen.siguiente()

    return Distribucion(clave="uniforme", nombre="Uniforme", tipo="continua",
                        parametros=f"a = {a:g}, b = {b:g}", metodo="directo: a + (b - a)·U",
                        muestrear=muestrear, densidad=densidad,
                        media=(a + b) / 2, varianza=(b - a) ** 2 / 12, eficiencia=None)


# 2. Beta(alfa, beta) con aceptación-rechazo.
#   Objetivo: f(x) = x^(alfa-1) · (1-x)^(beta-1) / B, con 0 < x < 1.
#   Candidato: X uniforme en (0, 1), con densidad g(x) = 1.
#   M es el valor más alto de f, que está en la moda: M = f(moda), moda = (alfa - 1) / (alfa + beta - 2).
#   Regla: U <= f(x) / (M · g(x)); como g(x) = 1 queda U <= f(x) / M.
#   Eficiencia teórica: 1/M (con alfa = 2, beta = 5 da M = 2,4576 y 40,69 %).
def crear_beta():
    alfa = p.BETA_ALFA
    beta = p.BETA_BETA
    # B es la constante que hace que el área bajo f sea 1: B = Γ(alfa)·Γ(beta) / Γ(alfa + beta)
    b = math.gamma(alfa) * math.gamma(beta) / math.gamma(alfa + beta)

    # Densidad Beta; fuera de (0, 1) vale 0
    def densidad(x):
        if 0 < x < 1:
            return x ** (alfa - 1) * (1 - x) ** (beta - 1) / b
        return 0.0

    moda = (alfa - 1) / (alfa + beta - 2)      # aquí f llega a su máximo (por eso alfa y beta > 1)
    cota = densidad(moda)                      # M = f(moda)

    # Repite hasta aceptar un candidato
    def muestrear(gen, conteo):
        while True:
            x = gen.siguiente()                 # candidato uniforme en (0, 1)
            u = gen.siguiente()                 # uniforme para decidir
            conteo.intentos += 1
            if u <= densidad(x) / cota:         # U <= f(x) / M
                conteo.aceptados += 1
                return x

    return Distribucion(clave="beta", nombre="Beta", tipo="continua",
                        parametros=f"α = {alfa:g}, β = {beta:g}",
                        metodo=f"aceptación-rechazo (propuesta uniforme, M = {cota:.4f})",
                        muestrear=muestrear, densidad=densidad,
                        media=alfa / (alfa + beta),
                        varianza=alfa * beta / ((alfa + beta) ** 2 * (alfa + beta + 1)),
                        eficiencia=100 / cota)


# 3. Erlang(k, tasa): es la suma de k exponenciales de la misma tasa
def crear_erlang():
    k = p.ERLANG_K
    tasa = p.ERLANG_TASA

    # f(x) = tasa^k · x^(k-1) · e^(-tasa·x) / (k-1)!, para x >= 0
    def densidad(x):
        if x >= 0:
            return tasa ** k * x ** (k - 1) * math.exp(-tasa * x) / math.factorial(k - 1)
        return 0.0

    # Se suman k exponenciales de tasa 1 y al final se divide entre la tasa
    def muestrear(gen, conteo):
        suma = 0.0
        for _ in range(k):
            suma += exponencial_estandar(gen)
        return suma / tasa

    return Distribucion(clave="erlang", nombre="Erlang", tipo="continua",
                        parametros=f"k = {k}, tasa = {tasa:g}",
                        metodo="suma de k exponenciales (Transformada Inversa)",
                        muestrear=muestrear, densidad=densidad,
                        media=k / tasa, varianza=k / tasa ** 2, eficiencia=None)


# 4. Triangular(a, c, b) con aceptación-rechazo.
#   Objetivo: el triángulo f(x) que sube de a hasta c y baja hasta b; su punto más alto es 2 / (b - a).
#   Candidato: X uniforme en (a, b), con densidad g(x) = 1 / (b - a).
#   M = (punto más alto de f) / g = (2 / (b - a)) / (1 / (b - a)) = 2.
#   Regla: U <= f(x) / (M · g(x)) = f(x) / (2 / (b - a)), o sea, f(x) dividido entre el pico.
#   Eficiencia teórica: 1/M = 50 % (es el 50 % que menciona la guía).
def crear_triangular():
    a = p.TRIANGULAR_A
    c = p.TRIANGULAR_C
    b = p.TRIANGULAR_B
    pico = 2 / (b - a)                          # M · g(x), que es la altura del triángulo

    # Densidad triangular: recta que sube antes de c y recta que baja después de c
    def densidad(x):
        if x < a or x > b:
            return 0.0
        if x < c:
            return 2 * (x - a) / ((b - a) * (c - a))
        return 2 * (b - x) / ((b - a) * (b - c))

    # Repite hasta aceptar un candidato
    def muestrear(gen, conteo):
        while True:
            x = a + (b - a) * gen.siguiente()   # candidato uniforme en (a, b)
            u = gen.siguiente()                 # uniforme para decidir
            conteo.intentos += 1
            if u <= densidad(x) / pico:         # U <= f(x) / (M · g(x))
                conteo.aceptados += 1
                return x

    return Distribucion(clave="triangular", nombre="Triangular", tipo="continua",
                        parametros=f"a = {a:g}, c = {c:g}, b = {b:g}",
                        metodo="aceptación-rechazo (propuesta uniforme, M = 2)",
                        muestrear=muestrear, densidad=densidad,
                        media=(a + b + c) / 3,
                        varianza=(a ** 2 + b ** 2 + c ** 2 - a * b - a * c - b * c) / 18,
                        eficiencia=50.0)


# 5. Exponencial(tasa) con la Transformada Inversa
def crear_exponencial():
    tasa = p.EXPONENCIAL_TASA

    # f(x) = tasa · e^(-tasa·x), para x >= 0
    def densidad(x):
        if x >= 0:
            return tasa * math.exp(-tasa * x)
        return 0.0

    # Exponencial de tasa 1 dividida entre la tasa: X = -ln(1 - U) / tasa
    def muestrear(gen, conteo):
        return exponencial_estandar(gen) / tasa

    return Distribucion(clave="exponencial", nombre="Exponencial", tipo="continua",
                        parametros=f"tasa = {tasa:g}", metodo="Transformada Inversa: -ln(1 - U) / tasa",
                        muestrear=muestrear, densidad=densidad,
                        media=1 / tasa, varianza=1 / tasa ** 2, eficiencia=None)


# 6. Gamma(forma, escala) con aceptación-rechazo.
#   Objetivo: Gamma(forma, 1), f(x) = x^(forma-1) · e^(-x) / Γ(forma). Al final se multiplica por la escala.
#   Candidato: X exponencial con media igual a la forma, g(x) = e^(-x/forma) / forma.
#   f(x) / g(x) es mayor en x = forma, y ahí vale M = forma^forma · e^(-(forma - 1)) / Γ(forma).
#   Regla: U <= f(x) / (M · g(x)); al simplificar queda
#          U <= (x / forma)^(forma - 1) · e^(-(x - forma) · (1 - 1/forma)).
#   Eficiencia teórica: 1/M (con forma = 2,5 da M = 1,6587 y 60,29 %).
def crear_gamma():
    forma = p.GAMMA_FORMA
    escala = p.GAMMA_ESCALA
    cota = forma ** forma * math.exp(-(forma - 1)) / math.gamma(forma)     # M

    # f(x) = x^(forma-1) · e^(-x/escala) / (Γ(forma) · escala^forma), para x > 0
    def densidad(x):
        if x > 0:
            return x ** (forma - 1) * math.exp(-x / escala) / (math.gamma(forma) * escala ** forma)
        return 0.0

    # Repite hasta aceptar un candidato
    def muestrear(gen, conteo):
        while True:
            x = forma * exponencial_estandar(gen)              # candidato con media = forma
            u = gen.siguiente()                                # uniforme para decidir
            conteo.intentos += 1
            razon = (x / forma) ** (forma - 1) * math.exp(-(x - forma) * (1 - 1 / forma))   # f / (M·g)
            if u <= razon:
                conteo.aceptados += 1
                return escala * x                              # se pasa de escala 1 a la escala pedida

    return Distribucion(clave="gamma", nombre="Gamma", tipo="continua",
                        parametros=f"forma = {forma:g}, escala = {escala:g}",
                        metodo=f"aceptación-rechazo (propuesta exponencial, M = {cota:.4f})",
                        muestrear=muestrear, densidad=densidad,
                        media=forma * escala, varianza=forma * escala ** 2, eficiencia=100 / cota)


# 7. Poisson(lambda) con la Transformada Inversa discreta: se suman P(X = 0), P(X = 1), ...
#    hasta que la suma pasa a U; el k donde se pasa es el valor generado.
def crear_poisson():
    lam = p.POISSON_LAMBDA

    # P(X = k) = e^(-lambda) · lambda^k / k!; vale 0 si x es negativo o no es entero.
    # Se calcula paso a paso, igual que en muestrear: así no aparecen lambda^k ni k!, que son enormes.
    def densidad(x):
        if x < 0 or x != int(x):
            return 0.0
        probabilidad = math.exp(-lam)           # P(X = 0)
        for i in range(1, int(x) + 1):
            probabilidad *= lam / i             # P(X = i) = P(X = i-1) · lambda / i
        return probabilidad

    # Búsqueda secuencial desde k = 0
    def muestrear(gen, conteo):
        u = gen.siguiente()
        k = 0
        probabilidad = math.exp(-lam)           # P(X = 0)
        acumulada = probabilidad                # P(X <= 0)
        # El tope k < 100000 es por seguridad: por redondeo la suma podría quedarse un poquito
        # debajo de 1 y, si U es muy cercano a 1, el ciclo no terminaría nunca.
        while u > acumulada and k < 100000:
            k += 1
            probabilidad *= lam / k             # P(X = k) = P(X = k-1) · lambda / k
            acumulada += probabilidad
        return float(k)

    return Distribucion(clave="poisson", nombre="Poisson", tipo="discreta",
                        parametros=f"λ = {lam:g}",
                        metodo="Transformada Inversa discreta (búsqueda secuencial)",
                        muestrear=muestrear, densidad=densidad,
                        media=lam, varianza=lam, eficiencia=None)


# 8. Johnson SU: X = xi + lambda · sinh((Z - gamma) / delta), con Z normal estándar
def crear_johnson():
    g = p.JOHNSON_GAMMA
    d = p.JOHNSON_DELTA
    xi = p.JOHNSON_XI
    lam = p.JOHNSON_LAMBDA
    w = math.exp(1 / (d * d))                   # se usa en la fórmula de la varianza

    # Densidad Johnson SU: es la normal evaluada en z = gamma + delta · asinh((x - xi) / lambda)
    def densidad(x):
        y = (x - xi) / lam
        z = g + d * math.asinh(y)
        return d / (lam * math.sqrt(2 * math.pi)) / math.sqrt(1 + y * y) * math.exp(-z * z / 2)

    # Se genera una normal estándar (que usa aceptación-rechazo) y se transforma
    def muestrear(gen, conteo):
        return xi + lam * math.sinh((normal_estandar(gen, conteo) - g) / d)

    return Distribucion(clave="johnson", nombre="Johnson SU", tipo="continua",
                        parametros=f"γ = {g:g}, δ = {d:g}, ξ = {xi:g}, λ = {lam:g}",
                        metodo="transformación de una normal estándar (generada con aceptación-rechazo)",
                        muestrear=muestrear, densidad=densidad,
                        media=xi - lam * math.exp(1 / (2 * d * d)) * math.sinh(g / d),
                        varianza=lam * lam / 2 * (w - 1) * (w * math.cosh(2 * g / d) + 1),
                        eficiencia=100 / math.sqrt(2 * math.e / math.pi))


# 9. Normal(mu, sigma): se genera Z con aceptación-rechazo y se hace X = mu + sigma · Z
def crear_normal():
    mu = p.NORMAL_MU
    sigma = p.NORMAL_SIGMA

    # Campana de Gauss
    def densidad(x):
        return math.exp(-(x - mu) ** 2 / (2 * sigma ** 2)) / (sigma * math.sqrt(2 * math.pi))

    # Se mueve y estira la normal estándar
    def muestrear(gen, conteo):
        return mu + sigma * normal_estandar(gen, conteo)

    return Distribucion(clave="normal", nombre="Normal", tipo="continua",
                        parametros=f"μ = {mu:g}, σ = {sigma:g}",
                        metodo="aceptación-rechazo (propuesta exponencial, M = raíz(2e/π)) y X = μ + σ·Z",
                        muestrear=muestrear, densidad=densidad,
                        media=mu, varianza=sigma ** 2, eficiencia=100 / math.sqrt(2 * math.e / math.pi))


# Devuelve las nueve distribuciones en el orden de la guía
def crear_distribuciones():
    return [crear_uniforme(), crear_beta(), crear_erlang(), crear_triangular(), crear_exponencial(),
            crear_gamma(), crear_poisson(), crear_johnson(), crear_normal()]
