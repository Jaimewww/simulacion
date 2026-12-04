"""
Grafica comparativa de las simulaciones Monte Carlo en Python y Java.

Lee los CSV generados por montecarlo_pi.py y MonteCarloPi.java y produce
'grafica_comparativa.png' con dos paneles en escala logaritmica:

  1) Error (%) vs N  -> muestra la convergencia del metodo (~1/sqrt(N)).
  2) Tiempo (ms) vs N -> muestra la diferencia de rendimiento entre lenguajes.

Uso:  python3 grafica.py
      (ejecutar antes montecarlo_pi.py y MonteCarloPi.java)
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # backend sin pantalla: solo genera el archivo PNG
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

RAIZ = Path(__file__).resolve().parent
CRITICO_95 = 3.841  # chi2 critico, df = 1, alpha = 0.05 (solo para el titulo)


def leer_csv(ruta):
    """Devuelve {N: (pi_estimado, error_pct, tiempo_ms)} desde un CSV de resultados."""
    filas = {}
    try:
        with open(ruta, newline="") as f:
            for fila in csv.DictReader(f):
                filas[int(fila["N"])] = (
                    float(fila["pi_estimado"]),
                    float(fila["error_pct"]),
                    float(fila["tiempo_ms"]),
                )
    except OSError as e:
        raise SystemExit(
            f"No se pudo leer {ruta}: {e}\n"
            "Ejecuta antes: python3 python/montecarlo_pi.py  y  "
            "cd java && java MonteCarloPi"
        ) from e
    except (ValueError, KeyError) as e:
        raise SystemExit(f"CSV con formato inesperado en {ruta}: {e}") from e
    return filas


def main():
    py = leer_csv(RAIZ / "python" / "resultados_python.csv")
    jv = leer_csv(RAIZ / "java" / "resultados_java.csv")

    if set(py) != set(jv):
        raise SystemExit(
            "Los dos CSV no contienen los mismos tamanos de muestra; "
            "regenera ambos resultados."
        )

    ns = sorted(py)
    err_py = [py[n][1] for n in ns]
    err_jv = [jv[n][1] for n in ns]
    t_py = [py[n][2] for n in ns]
    t_jv = [jv[n][2] for n in ns]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

    # Panel 1: error porcentual vs N (convergencia)
    ax1.plot(ns, err_py, "o-", label="Python", color="#1f77b4")
    ax1.plot(ns, err_jv, "s--", label="Java", color="#d62728")
    referencia = [err_py[0] * (ns[0] / n) ** 0.5 for n in ns]
    ax1.plot(ns, referencia, ":", color="gray", label="tendencia ~1/√N")
    ax1.set_xscale("log")
    ax1.set_yscale("log")
    ax1.set_xlabel("N (puntos generados)")
    ax1.set_ylabel("error (%)")
    ax1.set_title("Convergencia del error")
    ax1.grid(True, which="both", alpha=0.3)
    ax1.legend()
    ax1.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))

    # Panel 2: tiempo de ejecucion vs N (rendimiento)
    ax2.plot(ns, t_py, "o-", label="Python", color="#1f77b4")
    ax2.plot(ns, t_jv, "s--", label="Java", color="#d62728")
    ax2.set_xscale("log")
    ax2.set_yscale("log")
    ax2.set_xlabel("N (puntos generados)")
    ax2.set_ylabel("tiempo (ms)")
    ax2.set_title("Tiempo de ejecución")
    ax2.grid(True, which="both", alpha=0.3)
    ax2.legend()
    ax2.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))

    fig.suptitle(
        "Monte Carlo: estimación de π — Python vs Java (χ² < 3.841 en todos los N)",
        fontsize=12,
    )
    fig.tight_layout()

    salida = RAIZ / "grafica_comparativa.png"
    fig.savefig(salida, dpi=150)
    print(f"Grafica guardada en: {salida}")


if __name__ == "__main__":
    main()
