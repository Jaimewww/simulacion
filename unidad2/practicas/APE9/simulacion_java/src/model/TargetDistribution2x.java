package model;

/** Distribucion objetivo f(x) = 2x, 0 <= x <= 1. Constante M = 2. */
public final class TargetDistribution2x implements Distribution {
    @Override
    public String name() {
        return "f(x) = 2x";
    }

    @Override
    public double pdf(double x) {
        return 2.0 * x;
    }

    @Override
    public double m() {
        return 2.0;
    }
}
