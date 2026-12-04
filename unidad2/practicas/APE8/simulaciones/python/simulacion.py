import argparse
from pathlib import Path

import numpy as np
from distribuciones import Exponential, Uniform, sample
from graficos import save_plot

SIZE = 10_000
SEED = 42
RATES = (0.5, 1.0, 2.0)


def uniform_sample():
    generator = np.random.default_rng(SEED)
    sample = generator.random(SIZE)
    while np.any(zeros := (sample == 0)):
        sample[zeros] = generator.random(np.count_nonzero(zeros))
    return sample


def print_statistics(uniforms, samples, distributions):
    print(f"Muestra uniforme: {uniforms.size}")
    print(f"Uniforme: {uniforms.mean():.8f} {uniforms.var():.8f}")
    print(f"Muestra exponencial (lambda=0.5): {samples[0].size}")
    print("Primeros 10 pares (U, X):")
    for u, x in zip(uniforms[:10], samples[0][:10], strict=True):
        print(f"{u:.12f} {x:.12f}")
    print("lambda media_exp media_teo error_media_% var_exp var_teo error_var_%")
    for distribution, values in zip(distributions, samples, strict=True):
        mean, variance = values.mean(), values.var()
        expected_mean, expected_variance = distribution.mean, distribution.variance
        mean_error = 100 * abs(mean - expected_mean) / expected_mean
        variance_error = 100 * abs(variance - expected_variance) / expected_variance
        print(f"{distribution.rate:.1f} {mean:.8f} {expected_mean:.8f} {mean_error:.8f} "
              f"{variance:.8f} {expected_variance:.8f} {variance_error:.8f}")


def main():
    parser = argparse.ArgumentParser(description="Simulación por transformada inversa.")
    parser.add_argument("output", nargs="?", type=Path, default=Path("graficos-python"))
    output = parser.parse_args().output
    output.mkdir(parents=True, exist_ok=True)
    uniforms = sample(uniform_sample(), Uniform())
    distributions = [Exponential(rate) for rate in RATES]
    samples = [sample(uniforms, distribution) for distribution in distributions]
    exponential_series = [
        (values, f"λ = {distribution.rate:g}", distribution)
        for values, distribution in zip(samples, distributions, strict=True)
    ]
    print_statistics(uniforms, samples, distributions)
    save_plot(output, "uniforme", "Histograma de la muestra uniforme", "U", 1,
              [(uniforms, "Muestra uniforme", None)])
    save_plot(output, "exponencial", "Histograma y densidad exponencial", "X",
              float(samples[0].max()), exponential_series[:1])
    save_plot(output, "comparacion_lambda", "Comparación de tasas exponenciales", "X",
              float(samples[0].max()), exponential_series)


if __name__ == "__main__":
    main()
