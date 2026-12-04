"""Controlador de la practica APE 9 (MVC)."""
import model
import view

TRIAL_SIZES = [1000, 5000, 10000]
SEED = 42  # misma semilla que la version Java para comparar resultados


def run_experiment(distribution, sizes=TRIAL_SIZES, seed=SEED, plots=False):
    """Ejecuta las corridas con N = 1000, 5000 y 10000.

    Devuelve la lista de tuplas (n, aceptados, rechazados).
    """
    view.print_header(distribution.name)
    results = []
    for n in sizes:
        accepted, rejected = model.simulate(distribution, n, seed)
        results.append((n, accepted, rejected))
        view.print_row(n, len(accepted), len(rejected), 100.0 / distribution.m)
    view.print_footer()

    if plots:
        n_last, accepted_last, rejected_last = results[-1]
        view.save_plots(distribution, accepted_last, rejected_last)
    return results


def main():
    # 1) Distribucion principal f(x) = 2x (M = 2, eficiencia teorica 50%)
    run_experiment(model.target_2x())

    # 2) Actividad complementaria f(x) = 3x^2 (M = 3, eficiencia teorica 33.33%)
    run_experiment(model.target_3x2())

    # 3) Graficos con la corrida de N = 10000 para ambas distribuciones
    run_experiment(model.target_2x(), sizes=[10000], plots=True)
    run_experiment(model.target_3x2(), sizes=[10000], plots=True)


if __name__ == "__main__":
    main()
