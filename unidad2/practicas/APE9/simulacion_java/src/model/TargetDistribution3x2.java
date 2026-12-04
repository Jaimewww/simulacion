package model;

/** Distribucion objetivo f(x) = 3x^2, 0 <= x <= 1 (actividad complementaria). Constante M = 3. */
public final class TargetDistribution3x2 implements Distribution {
    @Override
    public String name() {
        return "f(x) = 3x^2";
    }

    @Override
    public double pdf(double x) {
        return 3.0 * x * x;
    }

    @Override
    public double m() {
        return 3.0;
    }
}
