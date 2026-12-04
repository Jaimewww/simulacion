import matplotlib
import numpy as np

matplotlib.use("Agg")
from matplotlib import pyplot as plt

BINS = 30
COLORS = ("#2463a6", "#c25317", "#248052")


def save_plot(output, name, title, xlabel, limit, series):
    figure, axis = plt.subplots(figsize=(7, 3.6), layout="constrained")
    edges = np.linspace(0, limit, BINS + 1)
    points = np.linspace(0, limit, 400)
    for (values, label, curve), color in zip(series, COLORS[:len(series)], strict=True):
        sample_label = f"Muestra ({label})" if curve is not None else label
        axis.hist(values, bins=edges, density=True, histtype="step", color=color, label=sample_label)
        if curve is not None:
            axis.plot(points, curve.density(points), "--", color=color, label=f"Teoría ({label})")
    axis.set(title=title, xlabel=xlabel, ylabel="Densidad", xlim=(0, limit), ylim=(0, None))
    axis.legend(fontsize=8)
    figure.savefig(output / f"{name}.png", dpi=160)
    plt.close(figure)
