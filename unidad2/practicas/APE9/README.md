# APE 09 · Simulación por aceptación-rechazo

Práctica de **Simulación**, ciclo 5, unidad 2 de la carrera de Computación (UNL). El objetivo es generar variables aleatorias con el método de aceptación-rechazo de Von Neumann y comparar la eficiencia experimental con la teórica. La práctica se implementó en **Java** y **Python**, con el patrón modelo–vista–controlador (MVC).

- [Guía de la práctica (PDF)](ape_guia%20simulacion%20semana%209.pdf)
- [Reporte técnico (LaTeX)](reporte_tecnico_APE_Computacion/reporte_tecnico_overleaf.tex)

## 1. Reproducir las simulaciones

Los comandos son para Bash. Ejecutalos desde la raíz de `APE9`, donde están `simulacion_java/` y `simulacion_python/`. Podés correr cada versión por separado.

### Java: compilar y ejecutar

Necesitás un **JDK** con `javac` y `java` disponibles. No hay dependencias externas.

```bash
(
  cd simulacion_java &&
  mkdir -p out &&
  javac -d out src/model/*.java src/view/*.java src/controller/*.java src/cli/*.java &&
  java -cp out cli.Main
)
```

La consola muestra tres corridas por distribución, con el número de candidatos, aceptados, rechazados, eficiencia experimental y eficiencia teórica. La versión Java no genera gráficas al ejecutarse.

### Python: instalar dependencias y ejecutar

Necesitás **Python 3** con `venv` y `pip`. Las gráficas usan **NumPy** y **Matplotlib**; no hace falta SciPy ni un notebook.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy matplotlib
( cd simulacion_python && python main.py )
```

Python muestra las tres corridas por distribución y luego vuelve a correr `N = 10 000` para generar las gráficas. Los archivos quedan en `simulacion_python/plots/`:

| Archivo | Contenido |
| --- | --- |
| `histograma_aceptados.png` | Histograma normalizado de los valores aceptados, con la densidad objetivo superpuesta. |
| `aceptacion_rechazo_curva.png` | Curva de densidad objetivo y valores `X` clasificados. La altura de los puntos es ilustrativa: no representa los valores `U` usados al decidir si se aceptaba cada candidato. |

**Importante:** las dos distribuciones usan los mismos nombres de archivo. Al terminar `main.py`, quedan las gráficas de la actividad complementaria, `f(x) = 3x²`. Para guardar ambas versiones, copiá o renombrá esos PNG antes de generar las de la actividad principal. Con el entorno virtual todavía activo, corré:

```bash
( cd simulacion_python && python -c 'import controller, model; controller.run_experiment(model.target_2x(), sizes=[10000], plots=True)' )
```

## 2. Qué simula la práctica

La distribución propuesta es uniforme en `[0, 1]`, con densidad `g(x) = 1`. Para cada uno de los `N` candidatos, se generan dos valores pseudoaleatorios uniformes: `X` (candidato) y `U` (auxiliar). Se acepta `X` si `U ≤ f(X) / (M · g(X))`, donde `M` es la cota máxima del cociente `f(x) / g(x)`.

| Actividad | Distribución objetivo | `M` | Regla de aceptación | Eficiencia teórica |
| --- | --- | ---: | --- | ---: |
| Principal | `f(x) = 2x` | 2 | `U ≤ X` | 50 % |
| Complementaria | `f(x) = 3x²` | 3 | `U ≤ X²` | 33,33 % |

Ambas versiones prueban `N = 1 000`, `5 000` y `10 000`. Para comprobar una fila, verificá que **aceptados + rechazados = N** y que la eficiencia reportada sea **100 × aceptados / N**, redondeada a dos decimales. La referencia teórica es **100 / M**; no es un valor que cada corrida deba igualar.

La semilla inicial es `42` en ambos lenguajes. Permite repetir la salida de cada versión por separado, pero Java y Python usan generadores distintos y no tienen por qué dar los mismos conteos. En Python la semilla se reinicia en cada corrida: con la misma distribución, las muestras de menor tamaño son prefijos de la secuencia de mayor tamaño, no ensayos independientes. Java continúa la secuencia entre tamaños dentro de cada distribución.

## 3. Dónde está cada parte del código

| Rol | Java (`simulacion_java/src/`) | Python (`simulacion_python/`) |
| --- | --- | --- |
| Modelo | `model/`: distribuciones y resultado de una corrida. | `model.py`: distribuciones y algoritmo de muestreo. |
| Vista | `view/ConsoleView.java`: salida por consola. | `view.py`: salida por consola y gráficas. |
| Controlador | `controller/SimulationController.java`: ejecuta el muestreo y coordina las corridas. | `controller.py`: coordina las corridas y solicita las gráficas. |
| Entrada | `cli/Main.java` | `main.py` |

## 4. Completar y compilar el reporte

1. Completá tu nombre, las tablas con los valores de la ejecución, el análisis de resultados, las respuestas a las preguntas de control y las conclusiones. La declaración de uso de IA está al final del `.tex`.
2. Si vas a actualizar las imágenes del reporte, copiá los dos PNG de la distribución que querés mostrar desde `simulacion_python/plots/` a `reporte_tecnico_APE_Computacion/figures/`. Regenerar las gráficas no reemplaza automáticamente las copias del reporte.
3. Para compilar en local con una instalación de LaTeX que incluya `pdflatex` y los paquetes de la plantilla, ejecutá:

   ```bash
   ( cd reporte_tecnico_APE_Computacion && pdflatex -halt-on-error reporte_tecnico_overleaf.tex )
   ```

   El reporte usa el logo, `figures/` y los fuentes de Java y Python para los anexos. Si preferís **Overleaf**, subí el contenido de `reporte_tecnico_APE_Computacion/` junto con las carpetas `simulacion_java/` y `simulacion_python/` en la raíz del proyecto de Overleaf (solo necesitás los fuentes). En esa copia del `.tex`, quitá el prefijo `../` de las rutas de `\lstinputlisting` y seleccioná `reporte_tecnico_overleaf.tex` como documento principal. Subir solo la carpeta del reporte deja los anexos sin sus archivos fuente.
