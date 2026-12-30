# APE-09: Método de aceptación-rechazo de Von Neumann

## Fundamento
Se generan `X ~ U(0,1)` y `U ~ U(0,1)`, y se acepta X si `U <= f(X) / (M·g(X))`, con `g(x) = 1`.

| Distribución | M | Criterio | Eficiencia teórica |
|---|--:|---|--:|
| f(x) = 2x | 2 | U <= X | 50 % |
| f(x) = 3x² | 3 | U <= X² | 33.33 % |

## Ejecución en Linux (Ubuntu/Debian)
    sudo apt update
    sudo apt install python3 python3-numpy python3-scipy python3-matplotlib default-jdk
    bash ejecutar.sh

## Resultados en Python (semilla 12345)

### f(x) = 2x
| Número de candidatos | Aceptados | Rechazados | Eficiencia |
|--:|--:|--:|--:|
| 1000 | 484 | 516 | 48.40 % |
| 5000 | 2485 | 2515 | 49.70 % |
| 10000 | 4999 | 5001 | 49.99 % |

### f(x) = 3x² (actividad complementaria)

| Número de candidatos | Aceptados | Rechazados | Eficiencia |
|--:|--:|--:|--:|
| 1000 | 323 | 677 | 32.30 % |
| 5000 | 1669 | 3331 | 33.38 % |
| 10000 | 3365 | 6635 | 33.65 % |

Java usa otro generador (`java.util.Random`), por lo que sus conteos son distintos, pero también se acercan a la eficiencia teórica. Sus resultados se muestran en consola.

La prueba Kolmogorov-Smirnov (SciPy) da p >= 0.05 en las seis simulaciones: no se rechaza que las muestras aceptadas sigan la distribución objetivo.

## Gráficas
![f_2x N=1000](graficas/f_2x_1000.png)
![f_2x N=5000](graficas/f_2x_5000.png)
![f_2x N=10000](graficas/f_2x_10000.png)
![f_3x2 N=1000](graficas/f_3x2_1000.png)
![f_3x2 N=5000](graficas/f_3x2_5000.png)
![f_3x2 N=10000](graficas/f_3x2_10000.png)

## Conclusiones
1. Las muestras aceptadas siguen la forma de la curva objetivo.
2. La eficiencia observada se aproxima a 1/M.
3. Con f(x) = 3x² se rechazan más candidatos porque M es mayor.
4. Al aumentar N, los resultados tienden a estabilizarse, aunque no mejoran necesariamente en cada ejecución.

## Preguntas de control

**1. ¿Cuál es el fundamento matemático del método?**
Se generan puntos uniformes bajo la curva M·g(x) y se conservan los que quedan bajo f(x). Las abscisas conservadas tienen densidad f.

**2. ¿Por qué es necesaria la constante M?**
Para garantizar que f(x) <= M·g(x) en todo el dominio, de modo que la probabilidad de aceptación no supere 1.

**3. ¿Qué representa U?**
Un número uniforme en (0,1) que decide si el candidato se acepta.

**4. ¿Por qué se rechazan algunos candidatos?**
Porque su punto (X, U·M·g(X)) queda por encima de f(X).

**5. ¿Qué relación existe entre M y la eficiencia?**
La eficiencia teórica es 1/M: a mayor M, menor eficiencia.

**6. ¿Qué pasa si la propuesta es muy diferente de la objetivo?**
M crece, hay más rechazos y se necesita más tiempo para obtener la misma cantidad de muestras.

**7. ¿Qué sucede al incrementar el número de muestras?**
Disminuye la variabilidad esperada y el histograma se acerca más a la curva teórica.

**8. ¿Cuándo conviene frente a la transformada inversa?**
Cuando la función de distribución acumulada no se puede calcular o invertir fácilmente.
