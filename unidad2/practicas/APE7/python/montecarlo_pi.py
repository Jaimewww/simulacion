"""
Estimacion de pi por el metodo de Monte Carlo.

Modelo: se generan puntos (x, y) uniformes en el cuadrado unitario [0,1)x[0,1).
Un punto cae dentro del cuarto de circulo unitario si x^2 + y^2 <= 1, de modo que
la probabilidad de caer dentro es pi/4 y por lo tanto:

    pi ~= 4 * (Nc / N)

donde Nc es el numero de puntos dentro del circulo y N el total de puntos.

Usa el generador MINSTD (Park-Miller) implementado manualmente para que la
secuencia sea reproducible y comparable con la version en Java.

Uso:  python3 montecarlo_pi.py
Salida: tabla en pantalla + resultados_python.csv
"""

import csv
import math
import time
from pathlib import Path

# Generador congruente multiplicativo MINSTD (Park-Miller, 1988)
M = 2147483647          # 2^31 - 1
A = 48271               # multiplicador
SEED = 42               # semilla de esta corrida (Java usa otra)


class Minstd:
    def __init__(self, seed):
        self.state = seed % M

    def next_uniform(self):
        self.state = (A * self.state) % M
        return self.state / M   # uniforme en [0, 1)


def estimar_pi(n, rng):
    """Devuelve (Nc, pi_estimado) tras generar n puntos."""
    nc = 0
    for _ in range(n):
        x = rng.next_uniform()
        y = rng.next_uniform()
        if x * x + y * y <= 1.0:
            nc += 1
    return nc, 4.0 * nc / n


def main():
    tamanos = [1_000, 10_000, 100_000, 1_000_000]
    filas = []
    for n in tamanos:
        rng = Minstd(SEED)
        t0 = time.perf_counter()
        nc, pi_est = estimar_pi(n, rng)
        dt = time.perf_counter() - t0
        error_pct = abs(pi_est - math.pi) / math.pi * 100.0
        filas.append((n, nc, pi_est, error_pct, dt * 1000.0))

    print(f"Monte Carlo - Estimacion de pi (Python, semilla = {SEED})")
    print()
    print(f"{'N':>12} | {'pi estimado':>12} | {'error (%)':>10} | {'tiempo (ms)':>12}")
    print("-" * 56)
    for n, _, pi_est, err, ms in filas:
        print(f"{n:>12,} | {pi_est:>12.6f} | {err:>10.4f} | {ms:>12.3f}")
    print(f"\nValor real de pi: {math.pi:.6f}")

    # Guardar resultados para la comparacion estadistica con Java
    salida = Path(__file__).resolve().parent / "resultados_python.csv"
    try:
        with open(salida, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["N", "Nc", "pi_estimado", "error_pct", "tiempo_ms", "semilla"])
            for n, nc, pi_est, err, ms in filas:
                w.writerow([n, nc, f"{pi_est:.9f}", f"{err:.6f}", f"{ms:.6f}", SEED])
        print(f"\nResultados guardados en: {salida}")
    except OSError as e:
        print(f"\nAviso: no se pudo guardar el CSV ({e}); la tabla en pantalla es valida.")


if __name__ == "__main__":
    main()
