# APE-05: Generador Congruencial Lineal en Python y Java

## Objetivo
Implementar el método LCG en Python y Java, comparar las secuencias y analizar sus propiedades.

    X(n+1) = (a · X(n) + c) mod m        U(n) = X(n) / m

Parámetros: `a = 1664525`, `c = 1013904223`, `m = 2^32`, semilla `12345` (segunda semilla: `54321`).

## Estructura
    APE-05/
    ├── python/lcg.py        Genera, analiza y grafica
    ├── python/comparar.py   Compara Python y Java
    ├── java/LCG.java        Mismo algoritmo en Java
    ├── datos/               10 000 valores por lenguaje y semilla (CSV)
    ├── graficas/            Secuencia, histograma y dispersión
    ├── ejecutar.sh          Ejecuta todo
    └── requirements.txt

## Ejecución en Linux (Ubuntu/Debian)
    sudo apt update
    sudo apt install python3 python3-matplotlib default-jdk
    bash ejecutar.sh

Para medir además el período completo recorriendo la secuencia:

    bash ejecutar.sh periodo

## Comparación de las primeras 20 observaciones (semilla 12345)

| n | X Python | X Java | U(n) | ¿Coincide? |
|--:|--:|--:|--:|:-:|
| 1 | 87628868 | 87628868 | 0.0204026857 | Sí |
| 2 | 71072467 | 71072467 | 0.0165478482 | Sí |
| 3 | 2332836374 | 2332836374 | 0.5431557945 | Sí |
| 4 | 2726892157 | 2726892157 | 0.6349040561 | Sí |
| 5 | 3908547000 | 3908547000 | 0.9100295138 | Sí |
| 6 | 483019191 | 483019191 | 0.1124616691 | Sí |
| 7 | 2129828778 | 2129828778 | 0.4958894053 | Sí |
| 8 | 2355140353 | 2355140353 | 0.5483488443 | Sí |
| 9 | 2560230508 | 2560230508 | 0.5961001171 | Sí |
| 10 | 3364893915 | 3364893915 | 0.7834504161 | Sí |
| 11 | 171172990 | 171172990 | 0.0398543174 | Sí |
| 12 | 3194601925 | 3194601925 | 0.7438012224 | Sí |
| 13 | 4148119648 | 4148119648 | 0.9658093676 | Sí |
| 14 | 316399679 | 316399679 | 0.0736675409 | Sí |
| 15 | 3004788882 | 3004788882 | 0.6996069294 | Sí |
| 16 | 1976948425 | 1976948425 | 0.4602941743 | Sí |
| 17 | 1702883732 | 1702883732 | 0.3964835154 | Sí |
| 18 | 4121112547 | 4121112547 | 0.9595212869 | Sí |
| 19 | 1744294886 | 1744294886 | 0.4061253010 | Sí |
| 20 | 4092090893 | 4092090893 | 0.9527641565 | Sí |

## Cambio de semilla

| Medida (10 000 valores) | Semilla 12345 | Semilla 54321 | Teórico |
|---|--:|--:|--:|
| Primer valor X(1) | 87628868 | 1238253532 | - |
| Media | 0.498770 | 0.498870 | 0.500000 |
| Varianza | 0.083020 | 0.083597 | 0.083333 |
| Valores repetidos | 0 | 0 | - |

Ninguna posición coincide entre las dos secuencias, pero sus propiedades estadísticas son similares.

## Gráficas
![Semilla 12345](graficas/secuencia_12345.png)
![Semilla 54321](graficas/secuencia_54321.png)

## Análisis del período
Según el teorema de Hull-Dobell, con `m = 2^32` el período es máximo si `c` es impar y `a - 1` es múltiplo de 4. Ambas condiciones se cumplen (`a - 1 = 4 × 416131`), así que el período es **4 294 967 296**. Se comprobó ejecutando `bash ejecutar.sh periodo`. Los 10 000 valores generados son apenas una pequeña parte del ciclo.

## Conclusiones
1. Python y Java producen la misma secuencia: 0 diferencias en los 10 000 valores de cada semilla.
2. La semilla cambia el punto de partida dentro del ciclo, pero no la longitud del período.
3. La media y la varianza se acercan a las de una distribución uniforme U(0,1).
4. Un período máximo no garantiza buena calidad. Con `m` potencia de 2, los bits menos significativos tienen períodos cortos (el último bit alterna entre 0 y 1).
5. Este generador sirve para simulaciones académicas, pero no para criptografía.

## Preguntas de control

**1. ¿Qué significa pseudoaleatorio?**
Son números que parecen aleatorios, pero se calculan con un algoritmo determinista y se pueden reproducir.

**2. ¿Qué función cumple la semilla?**
Es el valor inicial X(0). La misma semilla con los mismos parámetros produce la misma secuencia.

**3. ¿Qué significa período?**
Es la cantidad de valores que se generan antes de que la secuencia empiece a repetirse.

**4. ¿Qué ocurre si se utilizan parámetros inadecuados?**
El período puede ser muy corto, aparecen patrones o correlaciones y los resultados de la simulación quedan sesgados.

**5. ¿Qué ventaja tiene implementar el mismo algoritmo en dos lenguajes?**
Permite validar la implementación y detectar errores de desbordamiento, tipos de datos o precisión.
