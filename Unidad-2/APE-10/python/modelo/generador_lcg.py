# Generador congruencial lineal (LCG): de aquí salen todos los números aleatorios del programa.
# Es la base de la Actividad 1: cada distribución transforma estos números uniformes entre 0 y 1.
# Fórmula: X(n+1) = (a · X(n) + c) mod m, y el número uniforme es X(n+1) / m.


class GeneradorLCG:

    # Guarda las tres constantes y la semilla, que es el primer valor de X
    def __init__(self, a, c, m, semilla):
        self.a = a              # multiplicador
        self.c = c              # incremento
        self.m = m              # módulo: X siempre queda entre 0 y m - 1
        self.x = semilla        # valor actual; al inicio es la semilla

    # Devuelve el siguiente número uniforme entre 0 y 1 (puede salir 0, pero nunca 1)
    def siguiente(self):
        # Se calcula el nuevo X con la fórmula; el resto de dividir entre m lo deja entre 0 y m - 1
        self.x = (self.a * self.x + self.c) % self.m
        # Al dividir entre m queda entre 0 y (m - 1) / m, o sea, menor que 1
        return self.x / self.m
