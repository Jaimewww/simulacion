"""
Comparacion estadistica entre las corridas de Python y Java.

Propuesta: por cada tamano de muestra N se contrasta la hipotesis de que ambas
implementaciones provienen de la MISMA proporcion de exitos p = 1/4 (la
probabilidad de que un punto aleatorio caiga en el cuarto de circulo).

Test: Chi-cuadrado de homogeneidad de dos proporciones (2 x 2), df = 1.
Con Nc1 y Nc2 los conteos "dentro del circulo" de cada lenguaje:

    p_hat = (Nc1 + Nc2) / (N1 + N2)                      (proporcion agrupada)
    chi2  = (p1 - p2)^2 / (p_hat * (1 - p_hat) * (1/N1 + 1/N2))

Valor critico con df = 1 y alpha = 0.05: 3.841. Si chi2 < 3.841 no hay
evidencia de diferencia significativa entre los dos lenguajes.

Uso:  python3 comparacion.py
      (ejecutar antes montecarlo_pi.py y MonteCarloPi.java)
"""

import csv
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
CRITICO_95 = 3.841  # Chi-cuadrado critico, df = 1, alpha = 0.05


def leer_csv(ruta):
    """Devuelve {N: (Nc, tiempo_ms)} a partir del CSV de resultados."""
    filas = {}
    try:
        with open(ruta, newline="") as f:
            for fila in csv.DictReader(f):
                filas[int(fila["N"])] = (int(fila["Nc"]), float(fila["tiempo_ms"]))
    except OSError as e:
        raise SystemExit(
            f"No se pudo leer {ruta}: {e}\n"
            "Ejecuta antes: python3 python/montecarlo_pi.py  y  "
            "java -cp java MonteCarloPi"
        ) from e
    except (ValueError, KeyError) as e:
        raise SystemExit(f"CSV con formato inesperado en {ruta}: {e}") from e
    return filas


def chi2_dos_proporciones(n, nc1, nc2):
    """Chi-cuadrado de homogeneidad para dos conteos sobre el mismo n."""
    p1 = nc1 / n
    p2 = nc2 / n
    p_hat = (nc1 + nc2) / (2.0 * n)
    den = p_hat * (1.0 - p_hat) * (2.0 / n)
    if den == 0.0:
        return 0.0
    return (p1 - p2) ** 2 / den


def main():
    py = leer_csv(RAIZ / "python" / "resultados_python.csv")
    jv = leer_csv(RAIZ / "java" / "resultados_java.csv")
    if set(py) != set(jv):
        raise SystemExit(
            "Los dos CSV no contienen los mismos tamafos de muestra; "
            "regenera ambos resultados con las mismas corridas."
        )

    print("Comparacion estadistica Python vs Java")
    print("Test Chi-cuadrado de homogeneidad (df = 1, critico 0.95 = 3.841)")
    print()
    print(f"{'N':>12} | {'Nc Python':>10} | {'Nc Java':>10} | "
          f"{'chi2':>8} | {'p ~':>8} | {'¿Diferencia?':>12}")
    print("-" * 76)
    total_chi2 = 0.0
    for n in sorted(py):
        nc_py, _ = py[n]
        nc_jv, _ = jv[n]
        chi2 = chi2_dos_proporciones(n, nc_py, nc_jv)
        total_chi2 += chi2
        significativo = "SI" if chi2 >= CRITICO_95 else "no"
        print(f"{n:>12,} | {nc_py:>10,} | {nc_jv:>10,} | "
              f"{chi2:>8.4f} | {'<0.05' if chi2 >= CRITICO_95 else '>=0.05':>8} | "
              f"{significativo:>12}")
    print("-" * 76)
    print(f"{'chi2 total':>12} | {'':>10} | {'':>10} | "
          f"{total_chi2:>8.4f} | {'':>8} | "
          f"{'SI' if total_chi2 >= CRITICO_95 else 'no':>12}")
    print()
    print("Lectura: chi2 < 3.841 significa que no hay evidencia estadistica de")
    print("que las dos implementaciones estimen proporciones distintas; las")
    print("diferencias observadas son ruido muestral del metodo Monte Carlo.")


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError as e:
        print(f"Falta un archivo de resultados: {e}")
        print("Ejecuta antes: python3 python/montecarlo_pi.py  y  java -cp java MonteCarloPi")
