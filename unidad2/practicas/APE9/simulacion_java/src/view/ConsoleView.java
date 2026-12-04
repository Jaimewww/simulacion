package view;

import model.SimulationResult;

/** Salida de resultados por consola (texto plano tabulado). */
public final class ConsoleView {

    public void printHeader(String distributionName) {
        System.out.println("=== Metodo de aceptacion-rechazo de Von Neumann ===");
        System.out.println("Distribucion objetivo: " + distributionName);
        System.out.println();
        System.out.printf("%-12s | %-10s | %-11s | %-12s | %-12s%n",
                "N (candid.)", "Aceptados", "Rechazados", "Eficiencia", "Ef. teorica");
        System.out.println("-------------+------------+-------------+--------------+------------");
    }

    public void printRow(SimulationResult result, double theoreticalPercent) {
        System.out.printf("%-12d | %-10d | %-11d | %-11.2f%% | %-11.2f%%%n",
                result.nCandidates,
                result.acceptedCount(),
                result.rejectedCount(),
                result.efficiencyPercent(),
                theoreticalPercent);
    }

    public void printFooter() {
        System.out.println("-------------+------------+-------------+--------------+------------");
        System.out.println();
    }

    /** Muestra una muestra reducida de valores aceptados (los primeros 10). */
    public void printSample(SimulationResult result) {
        StringBuilder sb = new StringBuilder("Primeros valores aceptados: ");
        for (int i = 0; i < Math.min(10, result.accepted.size()); i++) {
            sb.append(String.format("X%d=%.4f ", i + 1, result.accepted.get(i)));
        }
        sb.append("...");
        System.out.println(sb);
    }
}
