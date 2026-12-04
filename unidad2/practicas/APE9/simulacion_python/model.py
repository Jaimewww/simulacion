"""Modelo del metodo de aceptacion-rechazo (MVC)."""


class Distribution:
    """Distribucion objetivo f(x) en [0, 1], con propuesta g(x) = 1."""

    def __init__(self, name, pdf, m):
        self.name = name
        self._pdf = pdf
        self.m = m  # constante de aceptacion M = max f(x)/g(x)

    def pdf(self, x):
        return self._pdf(x)

    def accept_ratio(self, x):
        """R = f(X) / (M * g(X)); con g(x) = 1 queda f(X)/M."""
        return self._pdf(x) / self.m


def target_2x():
    """Distribucion objetivo f(x) = 2x, 0 <= x <= 1. Constante M = 2."""
    return Distribution("f(x) = 2x", lambda x: 2.0 * x, 2.0)


def target_3x2():
    """Actividad complementaria f(x) = 3x^2, 0 <= x <= 1. Constante M = 3."""
    return Distribution("f(x) = 3x^2", lambda x: 3.0 * x * x, 3.0)


def simulate(distribution, n, seed=42):
    """Ejecuta el algoritmo de Von Neumann con N candidatos.

    Genera X ~ U(0,1) candidato y U ~ U(0,1); acepta si U <= R(X).
    Devuelve (lista_aceptados, lista_rechazados).
    """
    import random

    rng = random.Random(seed)
    accepted, rejected = [], []
    for _ in range(n):
        x = rng.random()
        u = rng.random()
        if u <= distribution.accept_ratio(x):
            accepted.append(x)
        else:
            rejected.append(x)
    return accepted, rejected


def efficiency(accepted_count, n):
    """Eficiencia experimental E = (NA / NG) * 100."""
    return 100.0 * accepted_count / n
