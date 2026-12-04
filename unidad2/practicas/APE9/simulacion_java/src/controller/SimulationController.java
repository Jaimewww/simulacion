package controller;

import java.io.IOException;
import java.io.PrintWriter;
import java.util.ArrayList;
import java.util.List;
import java.util.Random;

import model.Distribution;
import model.SimulationResult;
import view.ConsoleView;

/**
 * Coordina la simulacion: ejecuta cada corrida con N distinto,
 * reporta por consola y exporta p(X,Y) para graficar en Python.
 * Aceptacion: U <= f(X) / (M * g(X)), con g(x) = 1 -> U <= f(X)/M.
 */
public class SimulationController {
    private static final int[] TRIAL_SIZES = {1_000, 5_000, 10_000};

    private final Distribution target;
    private final ConsoleView view;
    private final Random random;

    public SimulationController(Distribution target, ConsoleView view) {
        this.target = target;
        this.view = view;
        this.random = new Random(42L); // misma semilla que la version Python
    }

    /** Ejecuta todas las corridas y devuelve los resultados. */
    public List<SimulationResult> runAll() {
        List<SimulationResult> results = new ArrayList<>();
        view.printHeader(target.name());
        for (int n : TRIAL_SIZES) {
            SimulationResult result = simulate(n);
            results.add(result);
            view.printRow(result, 100.0 / target.m());
            view.printSample(result);
        }
        view.printFooter();
        return results;
    }

    private SimulationResult simulate(int n) {
        List<Double> accepted = new ArrayList<>();
        List<Double> rejected = new ArrayList<>();
        double m = target.m();
        for (int i = 0; i < n; i++) {
            double x = random.nextDouble();
            double u = random.nextDouble();
            if (u <= target.pdf(x) / m) { // f(X)/(M*g(X)) con g(x) = 1
                accepted.add(x);
            } else {
                rejected.add(x);
            }
        }
        return new SimulationResult(n, accepted, rejected);
    }

    /** Exporta puntos (x, y) aceptados/rechazados para el grafico externo. */
    public void exportPoints(List<SimulationResult> results, String acceptedFile,
                             String rejectedFile) throws IOException {
        writePoints(acceptedFile, results.get(results.size() - 1).accepted);
        writePoints(rejectedFile, results.get(results.size() - 1).rejected);
    }

    private void writePoints(String file, List<Double> xs) throws IOException {
        try (PrintWriter out = new PrintWriter(file)) {
            for (double x : xs) {
                out.printf("%.6f %.6f%n", x, random.nextDouble());
            }
        }
    }
}
