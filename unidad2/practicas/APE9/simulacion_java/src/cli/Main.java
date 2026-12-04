package cli;

import controller.SimulationController;
import model.TargetDistribution2x;
import model.TargetDistribution3x2;
import view.ConsoleView;

/** Punto de entrada de la practica APE 9 (aceptacion-rechazo de Von Neumann). */
public final class Main {
    public static void main(String[] args) {
        ConsoleView view = new ConsoleView();

        // 1) Distribucion objetivo principal f(x) = 2x (M = 2, eficiencia teorica 50%)
        SimulationController mainRun = new SimulationController(new TargetDistribution2x(), view);
        mainRun.runAll();

        // 2) Actividad complementaria f(x) = 3x^2 (M = 3, eficiencia teorica 33.33%)
        SimulationController complementaryRun =
                new SimulationController(new TargetDistribution3x2(), view);
        complementaryRun.runAll();
    }
}
