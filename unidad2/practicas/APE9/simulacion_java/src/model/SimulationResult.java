package model;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;

/** Resultado de una corrida: candidatos aceptados y rechazados + eficiencia. */
public final class SimulationResult {
    public final int nCandidates;
    public final List<Double> accepted;
    public final List<Double> rejected;

    public SimulationResult(int nCandidates, List<Double> accepted, List<Double> rejected) {
        this.nCandidates = nCandidates;
        this.accepted = accepted;
        this.rejected = rejected;
    }

    public int acceptedCount() {
        return accepted.size();
    }

    public int rejectedCount() {
        return rejected.size();
    }

    /** Eficiencia experimental E = (NA / NG) * 100. */
    public double efficiencyPercent() {
        return 100.0 * accepted.size() / nCandidates;
    }
}
