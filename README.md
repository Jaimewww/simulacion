# Simulación

Trabajos prácticos de la asignatura **Simulación** (5.º ciclo, FEIRNNR — Carrera de Computación).

## Contenido

| Ruta | Práctica |
| --- | --- |
| `unidad1/practicas/APE1/` | APE 001 — Construcción y simulación computacional de un modelo matemático |
| `unidad1/practicas/APE2/APE2_SIMULACION/` | APE 002 — Comparación de modelos determinísticos, estocásticos, discretos y continuos |
| `unidad1/practicas/APE3/` | APE 003 — Simulación de un sistema de líneas de espera M/M/1 mediante SimPy |
| `unidad1/practicas/APE4/` | APE 004 — Modelo SIR en Java y NetLogo |
| `unidad2/practicas/APE5/` | APE 005 — Implementación y análisis del Generador Congruencial Lineal en Python y Java |
| `unidad2/practicas/APE6/` | APE 006 — Validación estadística de números pseudoaleatorios mediante Chi-cuadrado y Kolmogorov-Smirnov |
| `unidad2/practicas/APE7/` | APE 007 — Estimación de resultados mediante el método de Monte Carlo |
| `unidad2/practicas/APE8/` | APE 008 — Generación de variables aleatorias por transformada inversa |
| `unidad2/practicas/APE9/` | APE 009 — Generación de variables aleatorias por aceptación-rechazo |
| `unidad2/practicas/APE10/` | APE 010 — Análisis y generación computacional de distribuciones de probabilidad |

## APE 001 — Modelo de probabilidad de lluvia

Modelo del índice atmosférico `I = a·H + b·N + c·Tf`, con `H` humedad normalizada,
`N` nubosidad normalizada y `Tf` factor de temperatura.

- Modelo original: `I = 0.50H + 0.30N + 0.20Tf`
- Modelo ajustado: `I = 0.40H + 0.35N + 0.25Tf` (coeficientes aleatorios que suman 1)

Implementado en **Python** con matplotlib: genera la tabla horaria y las gráficas
en `unidad1/practicas/APE1/dist/`.

Instrucciones de ejecución en
[`unidad1/practicas/APE1/README.md`](unidad1/practicas/APE1/README.md).

## APE 002 — Modelos de crecimiento poblacional

Cuatro paradigmas de simulación del mismo sistema de crecimiento poblacional, comparados
sobre la serie observada `[1000, 1100, 1250, 1400, 1600, 1850, 2100]`:

| Modelo | Ecuación |
| --- | --- |
| Determinístico | `P(t) = P0 · e^(r·t)` |
| Discreto | `P[k+1] = P[k] + r·P[k]` |
| Estocástico | `P[k+1] = P[k] + r·P[k] + ruido`, `ruido ~ Normal(0, σ)` |
| Continuo (Euler) | `P[k+1] = P[k] + Δt·(r·P[k])` |

Implementado en **Python** con NumPy, Matplotlib y pandas. Al estimar la tasa `r` desde los
datos (`r = 0,1318`) el modelo discreto reduce su RMSE de 265,29 a 29,61, lo que muestra
que el mecanismo subyacente de la serie es multiplicativo por período.

Instrucciones, resultados y declaración de uso de IA en
[`unidad1/practicas/APE2/APE2_SIMULACION/README.md`](unidad1/practicas/APE2/APE2_SIMULACION/README.md).
El reporte técnico está en `unidad1/practicas/APE2/APE2_SIMULACION/reporte_tecnico_overleaf.tex`.

## APE 003 — Sistema de líneas de espera M/M/1

Simulación de una fila con **un solo servidor** usando **SimPy**: llegadas de Poisson
(λ), tiempos de servicio exponenciales (μ) y atención FIFO, sobre los tres escenarios
de la guía (ρ = 0,667 / 0,833 / 0,967).

Comparación teoría vs simulación con 10 réplicas por escenario (30 corridas
reproducibles): en los tres escenarios el valor teórico de la espera Wq cae dentro del
intervalo de confianza al 95 % de lo simulado, y la espera y la cola crecen de forma
acelerada al acercarse λ a μ (Wq simulado: 0,67 → 1,81 → 8,57).

Instrucciones de ejecución en
[`unidad1/practicas/APE3/README.md`](unidad1/practicas/APE3/README.md).
El reporte técnico (LaTeX + PDF, con análisis, preguntas de control, conclusiones y
declaración de uso de IA) está en `unidad1/practicas/APE3/reports/`.

## APE 004 — Modelo SIR en Java y NetLogo

Simulación por agentes de una población de 100 personas, con exportación CSV desde Java y comparación visual en NetLogo.

Código e instrucciones en [`unidad1/practicas/APE4/README.md`](unidad1/practicas/APE4/README.md). Esta práctica publica solo los fuentes y el README; el informe y los archivos generados se mantienen fuera del repositorio.
## Unidad 2 — APE 005 y APE 006, generación y validación de números pseudoaleatorios

**APE 005** (`unidad2/practicas/APE5/`): LCG con `a = 1664525`, `c = 1013904223`,
`m = 2^32` implementado en Python y Java (mismo algoritmo, aritmética modular de
32 bits sin `BigInteger`); 10 000 valores por semilla (12345 y 54321). Las secuencias
de ambos lenguajes son idénticas valor a valor (0 diferencias en 10 000), y los
parámetros garantizan el período completo `2^32` por la hipótesis de Hull–Dobell.

**APE 006** (`unidad2/practicas/APE6/`): validación estadística de tres configuraciones
clásicas de LCG (`glibc`, `java_random`, `zx81_bad`) con `n = 10 000` y `α = 0,05`,
pruebas de Chi-cuadrado y Kolmogorov-Smirnov implementadas desde cero; las tres pasan
ambas pruebas, y la paridad bit a bit entre Python y Java se verifica con
`check_parity.py`. Destacado: el generador deliberadamente malo (`zx81_bad`) pasa la
uniformidad y falla en independencia serial, lo que muestra que estas pruebas validan
propiedades, no demuestran aleatoriedad.

Instrucciones, resultados y el PDF del reporte de cada práctica en su
[`unidad2/practicas/APE5/README.md`](unidad2/practicas/APE5/README.md),
[`unidad2/practicas/APE6/README.md`](unidad2/practicas/APE6/README.md) y
[`unidad2/practicas/APE7/README.md`](unidad2/practicas/APE7/README.md).

**APE 007** (`unidad2/practicas/APE7/`): estimación de π por Monte Carlo con
el modelo `π ≈ 4·(Nc/N)` en Python y Java, usando el mismo generador MINSTD
(Park–Miller) implementado a mano en ambos lenguajes y semillas distintas
(42 y 2025). Tamaños de muestra de 1 000 a 1 000 000 puntos: el error baja de
~0.5–0.8 % a menos de 0.05 % siguiendo la tendencia `O(1/√N)`, Java corre
~30–40× más rápido, y la comparación Chi-cuadrado de homogeneidad (df = 1,
crítico 3.841) no muestra diferencia estadísticamente significativa entre
lenguajes en ningún tamaño de muestra.

## APE 008 — Transformada inversa

Generación de 10 000 valores uniformes y transformación a muestras exponenciales
para λ = 0,5, 1 y 2. Las versiones en Python y Java comparan los histogramas, la
media y la varianza empíricas con sus valores teóricos.

[Instrucciones y código](unidad2/practicas/APE8/README.md) ·
[Informe técnico (PDF)](unidad2/practicas/APE8/reporte_tecnico_APE_Computacion/reporte_tecnico_overleaf.pdf)

## APE 009 — Aceptación-rechazo de Von Neumann

Implementaciones en Java y Python con MVC. La práctica genera candidatos de una
uniforme en `[0, 1]` para obtener muestras de `f(x) = 2x` y, como actividad
complementaria, de `f(x) = 3x²`. Ambas versiones prueban 1 000, 5 000 y 10 000
candidatos; Python también genera los gráficos.

[Instrucciones y código](unidad2/practicas/APE9/README.md) ·
[Guía de práctica (PDF)](unidad2/practicas/APE9/ape_guia%20simulacion%20semana%209.pdf) ·
[Informe técnico (PDF)](unidad2/practicas/APE9/reporte_tecnico_APE_Computacion/reporte_tecnico_overleaf.pdf) ·
[Fuente LaTeX](unidad2/practicas/APE9/reporte_tecnico_APE_Computacion/reporte_tecnico_overleaf.tex)

## Unidad 2 — APE 010, distribuciones de probabilidad

**APE 010** (`unidad2/practicas/APE10/`): 10 000 muestras de las nueve distribuciones de
la guía (Uniforme, Beta, Erlang, Triangular, Exponencial, Gamma, Poisson, Johnson SU y
Normal) con semilla `12345`, comparación de media, varianza y desviación estándar
experimentales contra las teóricas de SciPy, y nueve gráficos con densidad o masa teórica
y ambas medias. Beta y Triangular usan aceptación-rechazo con propuesta uniforme y
`M = 2`: la aceptación observada (49,47 % y 49,20 %) queda frente al 50 % teórico.
Organizado como paquete `simulacion/` con 76 pruebas, documentación por módulo y la tabla
en `resultados/resultados.csv`.

Instrucciones, resultados y reporte en
[`unidad2/practicas/APE10/README.md`](unidad2/practicas/APE10/README.md).
