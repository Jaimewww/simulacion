import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Locale;

/**
 * Estimacion de pi por el metodo de Monte Carlo.
 *
 * Modelo: se generan puntos (x, y) uniformes en el cuadrado unitario [0,1)x[0,1).
 * Un punto cae dentro del cuarto de circulo unitario si x^2 + y^2 <= 1, de modo
 * que la probabilidad de caer dentro es pi/4 y por lo tanto:
 *
 *     pi ~= 4 * (Nc / N)
 *
 * Usa el generador MINSTD (Park-Miller) implementado manualmente para que la
 * secuencia sea reproducible y comparable con la version en Python.
 *
 * Uso:  java MonteCarloPi
 * Salida: tabla en pantalla + resultados_java.csv
 */
public class MonteCarloPi {

    // Generador congruente multiplicativo MINSTD (Park-Miller, 1988)
    private static final long M = 2147483647L; // 2^31 - 1
    private static final long A = 48271L;      // multiplicador
    private static final long SEED = 2025L;    // semilla de esta corrida (Python usa otra)

    /** Generador MINSTD con estado propio. */
    static final class Minstd {
        private long state;

        Minstd(long seed) {
            this.state = seed % M;
        }

        /** Devuelve un uniforme en [0, 1). */
        double nextUniform() {
            state = (A * state) % M;
            return state / (double) M;
        }
    }

    /** Devuelve {Nc, piEstimado} tras generar n puntos. */
    static double[] estimarPi(long n, Minstd rng) {
        long nc = 0;
        for (long i = 0; i < n; i++) {
            double x = rng.nextUniform();
            double y = rng.nextUniform();
            if (x * x + y * y <= 1.0) {
                nc++;
            }
        }
        return new double[]{nc, 4.0 * nc / n};
    }

    public static void main(String[] args) throws IOException {
        long[] tamanos = {1_000L, 10_000L, 100_000L, 1_000_000L};
        double piReal = Math.PI;

        System.out.println("Monte Carlo - Estimacion de pi (Java, semilla = " + SEED + ")");
        System.out.println();
        System.out.printf(Locale.US, "%12s | %12s | %10s | %12s%n",
                "N", "pi estimado", "error (%)", "tiempo (ms)");
        System.out.println("--------------------------------------------------------");

        StringBuilder csv = new StringBuilder();
        csv.append("N,Nc,pi_estimado,error_pct,tiempo_ms,semilla\n");
        for (long n : tamanos) {
            Minstd rng = new Minstd(SEED);
            long t0 = System.nanoTime();
            double[] res = estimarPi(n, rng);
            double ms = (System.nanoTime() - t0) / 1_000_000.0;
            long nc = (long) res[0];
            double piEst = res[1];
            double errorPct = Math.abs(piEst - piReal) / piReal * 100.0;

            System.out.printf(Locale.US, "%,12d | %12.6f | %10.4f | %12.3f%n",
                    n, piEst, errorPct, ms);
            csv.append(String.format(Locale.US, "%d,%d,%.9f,%.6f,%.6f,%d%n",
                    n, nc, piEst, errorPct, ms, SEED));
        }
        System.out.printf(Locale.US, "%nValor real de pi: %.6f%n", piReal);

        Path salida = Path.of("resultados_java.csv");
        Files.writeString(salida, csv.toString());
        System.out.println("\nResultados guardados en: " + salida.toAbsolutePath());
    }
}
