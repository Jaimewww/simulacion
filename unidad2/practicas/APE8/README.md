# APE 008 — Generación de variables aleatorias por transformada inversa

Python y Java generan 10 000 números uniformes con semilla fija y reutilizan la
muestra de cada versión para obtener exponenciales con λ = 0,5, 1 y 2. Ambos
programas imprimen las medidas empíricas y teóricas, y exportan tres gráficos.

## Ejecución

Desde `unidad2/practicas/APE8/`, con Python 3.10 o superior:

```bash
python3 -m pip install numpy matplotlib
python3 simulaciones/python/simulacion.py
```

Con JDK 17 o superior, sin bibliotecas adicionales:

```bash
mkdir -p build/java
javac --release 17 -d build/java simulaciones/java/*.java
java -cp build/java Simulacion
```

Python guarda los PNG en [`graficos-python/`](graficos-python/); Java guarda los
SVG en [`graficos-java/`](graficos-java/). Para probar las dos implementaciones:

```bash
python3 -m unittest discover -s simulaciones/python -v
```

## Informe

- [Informe técnico compilado (PDF)](reporte_tecnico_APE_Computacion/reporte_tecnico_overleaf.pdf)
- [Fuente LaTeX, bibliografía y figuras](reporte_tecnico_APE_Computacion/)
- [Guía de la práctica (PDF)](ape_guia%20simulacion%20semana%208%20%28Repaired%29.pdf)

Para recompilar el informe con Tectonic:

```bash
cd reporte_tecnico_APE_Computacion
tectonic reporte_tecnico_overleaf.tex
```
