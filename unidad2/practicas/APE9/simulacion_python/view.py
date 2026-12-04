"""Vista de consola y graficos (MVC)."""
import os


def print_header(distribution_name):
    print("=== Metodo de aceptacion-rechazo de Von Neumann ===")
    print("Distribucion objetivo:", distribution_name)
    print()
    print(f"{'N (candid.)':<12} | {'Aceptados':<10} | {'Rechazados':<11} | "
          f"{'Eficiencia':<11} | {'Ef. teorica':<11}")
    print("-" * 70)


def print_row(n, accepted, rejected, theoretical):
    eff = 100.0 * accepted / n
    print(f"{n:<12} | {accepted:<10} | {rejected:<11} | {eff:<10.2f}% | {theoretical:<10.2f}%")


def print_footer():
    print("-" * 70)
    print()


def save_plots(distribution, accepted, rejected, outdir="plots"):
    """Genera la curva f(x) con puntos aceptados/rechazados y el histograma."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    os.makedirs(outdir, exist_ok=True)

    xs = np.linspace(0, 1, 200)
    ys = [distribution.pdf(x) for x in xs]

    # Grafico 1: curva objetivo y candidatos
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(xs, ys, "r-", lw=2, label=f"f(x) = {distribution.name}")
    ux = np.random.RandomState(1).uniform(0, 1, len(accepted))
    ax.scatter(accepted, ux[: len(accepted)], s=4, c="green", alpha=0.5,
               label=f"Aceptados ({len(accepted)})")
    ax.scatter(rejected, np.random.RandomState(2).uniform(0, 1, len(rejected)),
               s=4, c="red", alpha=0.2, label=f"Rechazados ({len(rejected)})")
    ax.set_title("Aceptacion-rechazo: candidatos vs. curva objetivo")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x) / valores uniformes")
    ax.legend()
    fig.savefig(os.path.join(outdir, "aceptacion_rechazo_curva.png"), dpi=150)

    # Grafico 2: histograma de los valores aceptados
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(accepted, bins=20, density=True, alpha=0.6, color="steelblue",
            edgecolor="black", label="Histograma aceptados")
    ax.plot(xs, ys, "r-", lw=2, label=f"f(x) = {distribution.name}")
    ax.set_title("Histograma de valores aceptados")
    ax.set_xlabel("x")
    ax.set_ylabel("Densidad")
    ax.legend()
    fig.savefig(os.path.join(outdir, "histograma_aceptados.png"), dpi=150)
    plt.close("all")
    print(f"Graficos guardados en: {outdir}/")
