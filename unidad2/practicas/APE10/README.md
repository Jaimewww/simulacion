# Práctica 10 — Análisis y generación computacional de distribuciones de probabilidad

| Campo | Detalle |
| --- | --- |
| Asignatura | Simulación |
| Ciclo | 5.º ciclo — FEIRNNR, Carrera de Computación |
| Unidad | U2 — Generación de números pseudoaleatorios y de variables aleatorias |
| Práctica | Nro. 010 |
| Docente | José O. Guamán Q. |
| Estudiante | Jaime A. Landazuri |

## 1. Descripción

Generación computacional de **10 000 muestras** de las nueve distribuciones de la guía
(Uniforme, Beta, Erlang, Triangular, Exponencial, Gamma, Poisson, Johnson SU y Normal) con
una semilla fija (`12345`), cálculo de las medidas experimentales y teóricas (media,
varianza y desviación estándar) y representación gráfica de cada distribución con su
densidad o masa teórica y las dos medias.

El objetivo es comparar los resultados de la simulación con los valores teóricos y mostrar
cómo el muestreo por aceptación-rechazo alcanza la eficiencia teórica esperada.

## 2. Estructura

```
APE10/
├── main.py                  # punto de entrada: python main.py
├── requirements.txt         # dependencias con versiones verificadas
├── simulacion/
│   ├── __init__.py          # semilla y tamaño de muestra
│   ├── distribuciones.py    # catálogo único de las nueve distribuciones
│   ├── acotadas.py          # Uniforme, Beta y Triangular
│   ├── esperas.py           # Exponencial, Erlang y Gamma
│   ├── otras.py             # Poisson, Johnson SU y Normal
│   ├── tabla.py             # comparar(): tabla comparativa y CSV
│   ├── consola.py           # formatear_tabla(): salida en la terminal
│   ├── graficos.py          # graficar(): histograma o masa, densidad y medias
│   └── ejecucion.py         # ejecutar(): muestras, tabla y gráficos
├── tests/                   # 76 pruebas de los módulos y de la ejecución
├── docs/                    # explicación de cada módulo
├── resultados/
│   ├── resultados.csv       # tabla comparativa de la ejecución con semilla 12345
│   └── graficos/            # nueve PNG, uno por distribución
└── reportes/
    └── reporte_tecnico_APE010.pdf
```

## 3. Distribuciones y parámetros

| Distribución | Parámetros | Tipo | Muestreo |
| --- | --- | --- | --- |
| Uniforme | intervalo [0, 1) | continua | directo |
| Beta | α = 2, β = 3 | continua | aceptación-rechazo, `M = 2` |
| Triangular | mín 0, moda 0.5, máx 1 | continua | aceptación-rechazo, `M = 2` |
| Exponencial | escala 2 | continua | directo |
| Erlang | forma 3, escala 2 | continua | suma de tres exponenciales |
| Gamma | forma 2.5, escala 2 | continua | directo |
| Poisson | media 4 | discreta | directo |
| Johnson SU | a = 1, b = 2, localización 0, escala 1 | continua | transformación de la normal |
| Normal | media 0, desviación 1 | continua | directo |

Las tres distribuciones de tiempos de espera comparten la escala 2 para aislar el efecto de
la forma. En Beta y Triangular la propuesta es uniforme en [0, 1); la densidad de Beta llega
a `16/9` y la de Triangular a `2`, por lo que la envolvente `M = 2` da una aceptación
teórica del **50 %** en ambos casos.

## 4. Contrato de muestreo

Cada módulo expone `DISTRIBUCIONES`, un diccionario `nombre -> (modelo, muestrear)`:

- `modelo`: modelo teórico de `scipy.stats`, del que salen las medidas teóricas.
- `muestrear(rng, n) -> (muestras, intentos)`: usa solo el generador `rng` recibido.
  `intentos` es el número de propuestas en aceptación-rechazo y `None` en muestreo directo.

`ejecutar()` calcula las muestras una sola vez y las reutiliza en la tabla y en los
gráficos, así que ambas salidas describen exactamente los mismos datos. Para agregar una
distribución basta con registrarla en su módulo: el catálogo, la tabla y los gráficos la
toman sin cambios.

## 5. Cómo ejecutar

```bash
python -m pip install -r requirements.txt
python main.py                      # genera resultados.csv y graficos/*.png
python -m unittest discover -v      # ejecuta las pruebas
```

## 6. Resultados de la ejecución con semilla 12345

| Distribución | Media teórica | Media experimental | Varianza teórica | Varianza experimental | Desv. est. teórica | Desv. est. experimental | Propuestas | Aceptación exp. / teór. |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Uniforme(0, 1) | 0.5000 | 0.4959 | 0.0833 | 0.0820 | 0.2887 | 0.2863 | 10 000 | no aplica |
| Beta(2, 3) | 0.4000 | 0.3981 | 0.0400 | 0.0391 | 0.2000 | 0.1978 | 20 214 | 49.47 % / 50 % |
| Triangular(0, 0.5, 1) | 0.5000 | 0.4963 | 0.0417 | 0.0430 | 0.2041 | 0.2075 | 20 326 | 49.20 % / 50 % |
| Exponencial(escala 2) | 2.0000 | 1.9894 | 4.0000 | 3.9675 | 2.0000 | 1.9919 | 10 000 | no aplica |
| Erlang(forma 3, escala 2) | 6.0000 | 5.9722 | 12.0000 | 12.1284 | 3.4641 | 3.4826 | 10 000 | no aplica |
| Gamma(forma 2.5, escala 2) | 5.0000 | 4.9894 | 10.0000 | 9.6958 | 3.1623 | 3.1138 | 10 000 | no aplica |
| Poisson(media 4) | 4.0000 | 4.0129 | 4.0000 | 3.9611 | 2.0000 | 1.9903 | 10 000 | no aplica |
| Johnson SU(a 1, b 2) | -0.5905 | -0.5848 | 0.4234 | 0.4102 | 0.6507 | 0.6405 | 10 000 | no aplica |
| Normal(0, 1) | 0.0000 | -0.0066 | 1.0000 | 1.0136 | 1.0000 | 1.0068 | 10 000 | no aplica |

La columna **Propuestas** indica cuántas extracciones del generador fueron necesarias
para reunir las 10 000 muestras aceptadas: en Beta y Triangular es el número de
intentos de la aceptación-rechazo y en el resto coincide con el tamaño de la muestra,
porque no se descarta ninguna propuesta.

La tabla completa, con las diez columnas, está en
[`resultados/resultados.csv`](resultados/resultados.csv). Los gráficos están en
`resultados/graficos/`: cada uno incluye el histograma normalizado (o las frecuencias
relativas en Poisson), la densidad o masa teórica, la media experimental y la media
teórica, con título, ejes, leyenda y cuadrícula.

La varianza y la desviación estándar experimentales se calculan con `ddof = 0`.

## 7. Pruebas

```bash
python -m unittest discover -v
```

Las 76 pruebas verifican el contrato de muestreo de cada módulo, las medidas teóricas, la
exportación del CSV y que `main.py` genere nueve filas y nueve gráficos reproducibles con
la misma semilla.

## 8. Reporte

El reporte técnico está en
[`reportes/reporte_tecnico_APE010.pdf`](reportes/reporte_tecnico_APE010.pdf). El análisis de
resultados y las preguntas de control se completan en la entrega individual.

## 9. Trabajo en equipo

La implementación se dividió en cinco tareas (T1 a T5), cada una con su issue, su rama
`feat/ape10-*` y su pull request revisado antes de integrarse:

| Tarea | Contenido |
| --- | --- |
| T1 | Distribuciones acotadas: Uniforme, Beta y Triangular |
| T2 | Tiempos de espera: Exponencial, Erlang y Gamma |
| T3 | Poisson, Johnson SU y Normal |
| T4 | Tabla comparativa y exportación CSV |
| T5 | Gráficos y ejecución integrada |
