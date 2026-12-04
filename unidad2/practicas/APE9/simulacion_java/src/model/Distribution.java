package model;

/**
 * Distribucion de probabilidad objetivo g (propuesta) y f (objetivo) del
 * metodo de aceptacion-rechazo. En esta practica g(x) = 1 (uniforme),
 * por lo que constante M = max f(x)/g(x) coincide con el maximo de f(x).
 */
public interface Distribution {
    String name();

    /** Densidad f(x) evaluada en x, para 0 <= x <= 1. */
    double pdf(double x);

    /** Constante de aceptacion M = max f(x)/g(x) con g(x) = 1. */
    double m();

    /** Criterio de aceptacion simplificado R = f(X) / (M * g(X)); g(x) = 1. */
    default double acceptRatio(double x) {
        return pdf(x) / (m() * 1.0);
    }
}
