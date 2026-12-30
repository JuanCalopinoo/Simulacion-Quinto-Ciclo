# APE-06: Validación estadística con Chi-cuadrado y Kolmogorov-Smirnov

## Objetivo
Comprobar si los números de un generador congruencial lineal (LCG) son compatibles con una distribución U(0,1), usando Python y Java.

- H0: X ~ U(0,1)
- H1: X no sigue U(0,1)
- α = 0.05, 10 000 números, 10 intervalos (9 grados de libertad)

## Configuraciones

| Config. | Semilla | a | c | m | Descripción |
|:-:|--:|--:|--:|--:|---|
| A | 12345 | 1664525 | 1013904223 | 2^32 | Parámetros de APE-05 |
| B | 54321 | 1664525 | 1013904223 | 2^32 | Otra semilla |
| C | 7 | 5 | 3 | 64 | Período 64 |
| D | 1 | 13 | 0 | 64 | Período 16 |

## Ejecución en Linux (Ubuntu/Debian)
    sudo apt update
    sudo apt install python3 python3-numpy python3-pandas python3-matplotlib default-jdk
    bash ejecutar.sh

## Resultados (Python y Java coinciden)

| Config. | χ² | p (χ²) | D | p (KS) | Valores distintos | Decisión |
|:-:|--:|--:|--:|--:|--:|---|
| A | 14.1600 | 0.116746 | 0.005960 | 0.868567 | 10000 | No se rechaza H0 |
| B | 7.2340 | 0.612771 | 0.007481 | 0.628804 | 10000 | No se rechaza H0 |
| C | 59.5440 | < 0.000001 | 0.016125 | 0.010892 | 64 | Se rechaza H0 |
| D | 937.5000 | < 0.000001 | 0.046875 | < 0.000001 | 16 | Se rechaza H0 |

## Comparación de los primeros 10 números (configuración A)

| n | X Python | X Java | U |
|--:|--:|--:|--:|
| 1 | 87628868 | 87628868 | 0.0204026857 |
| 2 | 71072467 | 71072467 | 0.0165478482 |
| 3 | 2332836374 | 2332836374 | 0.5431557945 |
| 4 | 2726892157 | 2726892157 | 0.6349040561 |
| 5 | 3908547000 | 3908547000 | 0.9100295138 |
| 6 | 483019191 | 483019191 | 0.1124616691 |
| 7 | 2129828778 | 2129828778 | 0.4958894053 |
| 8 | 2355140353 | 2355140353 | 0.5483488443 |
| 9 | 2560230508 | 2560230508 | 0.5961001171 |
| 10 | 3364893915 | 3364893915 | 0.7834504161 |

La comparación completa la hace `python/comparar.py`: 0 diferencias en las cuatro configuraciones.

## Gráficas
![A](graficas/config_A.png)
![B](graficas/config_B.png)
![C](graficas/config_C.png)
![D](graficas/config_D.png)

## Nota sobre el valor p
El valor p de Chi-cuadrado se calcula con la función gamma incompleta y el de KS con la distribución asintótica de Kolmogorov, por lo que no se necesita SciPy.

## Conclusiones
1. Python y Java generan las mismas secuencias y obtienen los mismos estadísticos.
2. En A y B no hay evidencia suficiente para rechazar la uniformidad.
3. C y D se rechazan porque su período es muy corto y los mismos valores se repiten muchas veces.
4. Los parámetros influyen mucho más en la calidad que el cambio de semilla entre A y B.
5. Superar estas pruebas solo indica uniformidad; no demuestra independencia ni aleatoriedad verdadera.

## Preguntas de control

**1. ¿Qué es la hipótesis nula?**
Es la suposición que se pone a prueba. Aquí, que los números siguen una distribución U(0,1).

**2. ¿Qué representa el valor p?**
La probabilidad de obtener un resultado igual o más extremo que el observado si H0 fuera verdadera.

**3. ¿Qué significa rechazar H0?**
Que los datos son poco compatibles con H0 al nivel de significancia elegido (p < 0.05).

**4. ¿Qué diferencia existe entre Chi-cuadrado y KS?**
Chi-cuadrado compara frecuencias agrupadas en intervalos. KS compara la distribución acumulada usando cada dato, sin agrupar.

**5. ¿Por qué una prueba no demuestra que un generador sea verdaderamente aleatorio?**
Porque solo evalúa una propiedad en una muestra. No rechazar H0 no la demuestra, y un algoritmo determinista puede pasar la prueba y tener patrones.
