# Práctica 07 — Estimación de resultados mediante el método de Monte Carlo

| Campo | Detalle |
| --- | --- |
| Asignatura | Simulación |
| Ciclo | 5.º ciclo — FEIRNNR, Carrera de Computación |
| Unidad | U2 — Generación de números pseudoaleatorios y generación de variables aleatorias |
| Práctica | Nro. 07 |
| Docente | José O. Guamán Q. |
| Estudiante | Jaime A. Landazuri |

## 1. Descripción de la práctica

El método **Monte Carlo** usa muestras aleatorias para aproximar resultados
numéricos. Para estimar **π** se generan puntos aleatorios (x, y) uniformes en
el cuadrado unitario [0,1) × [0,1). Un punto cae dentro del cuarto de círculo
unitario si x² + y² ≤ 1, por lo que la probabilidad de que eso ocurra es π/4:

```text
π ≈ 4 · (Nc / N)
```

donde **Nc** es el número de puntos dentro del círculo y **N** el total de
puntos generados.

El experimento se ejecuta para los tamaños de muestra **1 000, 10 000,
100 000 y 1 000 000** de puntos, en **Python** y en **Java**, registrando por
cada corrida: la estimación de π, el **error porcentual** respecto al valor
real (|π_est − π| / π × 100) y el **tiempo de ejecución** del bucle de
muestreo.

## 2. Decisiones de diseño

| Aspecto | Decisión | Motivo |
|---|---|---|
| Modelo | Punto en el cuarto de círculo, bucle puro (sin NumPy) | Es el modelo más simple posible y hace justa la comparación de tiempos entre lenguajes (mismo algoritmo literal en ambos) |
| PRNG | Generador **MINSTD** (Park–Miller, 1988): `s ← (48271·s) mod 2³¹−1`, implementado a mano en ambos lenguajes | La secuencia queda determinada por la semilla y no por el RNG interno de cada lenguaje, así la comparación depende solo del muestreo |
| Semillas | Python usa `42`, Java usa `2025` | Semillas distintas → secuencias distintas → la comparación estadística es significativa. (Con la misma semilla y el mismo PRNG los resultados serían idénticos y el contraste sería trivial) |
| Medición | `time.perf_counter()` (Python) y `System.nanoTime()` (Java) | Relojes de alta resolución; se mide solo el bucle de muestreo, sin impresión ni E/S |

## 3. Estructura del proyecto

```text
APE7/
├── README.md                    ← este documento
├── comparacion.py               ← tabla estadística Chi-cuadrado Python vs Java
├── grafica.py                   ← gráfica comparativa (error y tiempo vs N)
├── grafica_comparativa.png      ← imagen generada por grafica.py
├── python/
│   └── montecarlo_pi.py         ← simulación en Python (+ resultados_python.csv)
└── java/
    └── MonteCarloPi.java        ← simulación en Java (+ resultados_java.csv)
```

Los archivos `resultados_python.csv` y `resultados_java.csv` se generan al
ejecutar cada simulación (columnas: `N, Nc, pi_estimado, error_pct,
tiempo_ms, semilla`).

## 4. Pasos para la reproducción

Requisitos: **Python 3** y **JDK 8+** instalados (por ejemplo, en
Ubuntu/Debian: `sudo apt install python3 python3-pip openjdk-17-jdk`).

```bash
# 1. Ejecutar la simulación en Python
python3 python/montecarlo_pi.py

# 2. Compilar y ejecutar la simulación en Java (desde su carpeta,
#    para que el CSV quede junto al programa)
cd java
javac MonteCarloPi.java
java MonteCarloPi
cd ..

# 3. Generar la comparación estadística (necesita los dos CSV anteriores)
python3 comparacion.py

# 4. Generar la gráfica comparativa (requiere matplotlib)
python3 grafica.py
```

### 4.1 Instalación de matplotlib

Solo el paso 4 (la gráfica) necesita una librería externa; la simulación y
el test Chi-cuadrado usan únicamente la librería estándar de Python.

```bash
# Instalar matplotlib (global o por usuario)
pip install matplotlib          # o: pip3 install matplotlib
# Si el sistema no permite instalar globalmente:
pip install --user matplotlib

# Alternativa recomendada: entorno virtual del proyecto
python3 -m venv .venv
source .venv/bin/activate
pip install matplotlib

# Verificar la instalación
python3 -c "import matplotlib; print(matplotlib.__version__)"
```

Si usas el entorno virtual, activarlo (`.venv/bin/activate`) antes de
repetir el paso 4.

## 5. Resultados obtenidos (máquina de referencia)

### 5.1 Python (semilla 42)

```text
Monte Carlo - Estimacion de pi (Python, semilla = 42)

           N |  pi estimado |  error (%) |  tiempo (ms)
--------------------------------------------------------
       1,000 |     3.168000 |     0.8406 |        0.271
      10,000 |     3.157600 |     0.5095 |        2.879
     100,000 |     3.151760 |     0.3236 |       27.975
   1,000,000 |     3.143060 |     0.0467 |      287.002

Valor real de pi: 3.141593
```

### 5.2 Java (semilla 2025)

```text
Monte Carlo - Estimacion de pi (Java, semilla = 2025)

           N |  pi estimado |  error (%) |  tiempo (ms)
--------------------------------------------------------
       1,000 |     3.140000 |     0.0507 |        0.089
      10,000 |     3.142000 |     0.0130 |        0.616
     100,000 |     3.143640 |     0.0652 |        4.417
   1,000,000 |     3.141856 |     0.0084 |        8.610

Valor real de pi: 3.141593
```

> Los tiempos dependen del hardware y la carga de la máquina; al reproducir el
> experimento obtendrás valores distintos, aunque el orden de magnitud de la
> relación Python/Java se mantiene.

## 6. Comparación estadística propuesta: Chi-cuadrado de homogeneidad

Para comparar objetivamente a los dos lenguajes (más allá de mirar los
decimales "a ojo") se propone un **test Chi-cuadrado de homogeneidad de dos
proporciones** (tabla 2×2) por cada tamaño de muestra:

- **H₀:** ambas implementaciones provienen de la misma probabilidad de éxito
  p = 1/4 (un punto cae dentro del cuarto de círculo con probabilidad π/4).
- **Estadístico:** con Nc_py y Nc_java los conteos "dentro" de cada lenguaje
  sobre el mismo N:

  ```
  p̂    = (Nc_py + Nc_java) / (2N)                    (proporción agrupada)
  χ²   = (p_py − p_java)² / ( p̂ (1 − p̂) (2/N) )
  ```

- **Decisión:** χ² con 1 grado de libertad; valor crítico al 95 % = **3.841**.
  Si χ² ≥ 3.841, la diferencia entre lenguajes es estadísticamente
  significativa; si χ² < 3.841, solo es ruido muestral de Monte Carlo.

Resultado de la corrida de referencia (`python3 comparacion.py`):

```text
Comparacion estadistica Python vs Java
Test Chi-cuadrado de homogeneidad (df = 1, critico 0.95 = 3.841)

           N |  Nc Python |    Nc Java |     chi2 |      p ~ | ¿Diferencia?
----------------------------------------------------------------------------
       1,000 |        792 |        785 |   0.1469 |   >=0.05 |           no
      10,000 |      7,894 |      7,855 |   0.4544 |   >=0.05 |           no
     100,000 |     78,794 |     78,591 |   1.2288 |   >=0.05 |           no
   1,000,000 |    785,765 |    785,464 |   0.2690 |   >=0.05 |           no
----------------------------------------------------------------------------
  chi2 total |            |            |   2.0991 |          |           no
```

**Conclusión del test:** en ningún tamaño de muestra se rechaza H₀
(χ² total = 2.099 < 3.841). Estadísticamente, Python y Java producen
estimaciones equivalentes: la diferencia entre ambas corre de cada N es
ruido muestral del método, no una propiedad del lenguaje.

Extensión posible: repetir cada corrida R veces (p. ej. 30 repeticiones con
semillas 1…30) y comparar las distribuciones de π estimado con una prueba
Chi-cuadrado sobre histogramas por bandas, o con un test t de Welch; queda
como trabajo opcional.

### 6.1 Gráfica comparativa

El script `grafica.py` genera `grafica_comparativa.png` con dos paneles en
escala logarítmica: la convergencia del error respecto a la tendencia
teórica ~1/√N y el tiempo de ejecución de ambos lenguajes.

![Gráfica comparativa](grafica_comparativa.png)

Lectura de la gráfica: en el panel izquierdo ambas curvas descienden
siguiendo la pendiente de 1/√N (el zigzag de Java con N = 10 000 → 100 000
ilustra que el error puntual es aleatorio y no monótono); en el panel
derecho la curva de Java se mantiene ~30–40× por debajo de la de Python.

## 7. Análisis de resultados

1. **¿Cómo cambia la estimación al aumentar N?** Las estimaciones tienden a
   converger hacia 3.141593; con N = 1 000 la desviación puede ser grande
   (Python: 3.168) y con N = 1 000 000 ambas quedan a menos del 0.05 %.
2. **Relación N ↔ error:** el error del método decrece en promedio como
   O(1/√N): para dividir el error por 2 hay que cuadrar la muestra. Por eso
   la mejora de 10 000 → 1 000 000 es marcada, mientras que de 1 000 → 10 000
   el error apenas baja.
3. **Mejor aproximación:** en esta corrida, Java con N = 1 000 000
   (3.141856, error 0.0084 %) y Python con N = 1 000 000 (3.143060,
   error 0.0467 %).
4. **¿Qué lenguaje fue más rápido?** Java en todos los tamaños
   (~8.6 ms vs ~287 ms con N = 1 000 000, ≈ 35× más rápido): es un lenguaje
   compilado a bytecode JIT con primitivas numéricas nativas, mientras que
   CPython interpreta cada instrucción del bucle.
5. **¿Por qué pueden diferir los resultados?** Por la semilla distinta (las
   secuencias pseudoaleatorias no son las mismas) y por el generador interno
   de cada lenguaje; el modelo y el algoritmo son idénticos.
6. **Importancia del PRNG:** Monte Carlo sustituye el azar real por números
   pseudoaleatorios; si el generador no fuera uniforme o tuviera correlaciones,
   la estimación quedaría sesgada sin que el programa lo advierta.
7. **¿Más puntos garantizan mejor resultado?** No en cada ejecución
   individual: el error es aleatorio y no monótono (Java con N = 100 000
   tuvo más error que con N = 10 000 en esta corrida). Lo que sí mejora en
   promedio es la *esperanza* del error, a razón de 1/√N.
8. **Aplicaciones reales:** integración numérica y colocación de circuitos en
   ingeniería, valuación de opciones y riesgo (VaR) en economía/finanzas,
   muestreo de redes y estimación de confiabilidad en informática, y
   física estadística (cadenas de Markov Monte Carlo) en ciencias.

## 8. Respuestas a las preguntas de control

1. **¿Qué es Monte Carlo?** Una familia de métodos que aproxima cantidades
   deterministas mediante muestreo aleatorio repetido y estadística de los
   resultados (aquí: una probabilidad geométrica → π).
2. **¿Por qué disminuye el error al aumentar las muestras?** Por la Ley de
   los Grandes Números: el promedio de N muestras converge a la esperanza, y
   la desviación típica del estimador baja como 1/√N.
3. **Precisión vs costo computacional:** para ganar un dígito de precisión
   (10× menos error) hacen falta 100× más muestras; la precisión crece lento
   y el costo lineal rápido. Ese trade-off es la limitación central del método.
4. **Diferencias Python vs Java:** Java resultó ~30–40× más rápido con el
   mismo algoritmo; estadísticamente las estimaciones son equivalentes
   (Chi-cuadrado no significativa). La diferencia es de rendimiento, no de
   calidad de estimación.
5. **Otros problemas donde se usa:** estimación de integrales imposibles
   analíticamente, simulación de filas y sistemas (cola M/M/1), fiabilidad de
   sistemas, juegos y decisiones (matching pennies, backgammon),(renderizado
   fotorealista path-tracing) y entrenamiento/evaluación de modelos con
   muestreo aleatorio (p. ej. Monte Carlo Tree Search en AlphaGo).

## 9. Conclusiones

- El modelo π ≈ 4·(Nc/N) se implementó de forma idéntica en Python y Java y
  ambos convergen al valor real conforme crece N, con error del orden de 1/√N.
- Java mostró menor tiempo de ejecución en todos los tamaños de muestra,
  mientras que la calidad de la estimación es estadísticamente equivalente
  entre ambos lenguajes (χ² < 3.841 en todos los contrastes).
- La reproducibilidad del experimento queda asegurada por el PRNG MINSTD con
  semilla fija por lenguaje, lo que permite que cualquier persona repita la
  práctica y obtenga las mismas estimaciones (los tiempos sí variarán).
