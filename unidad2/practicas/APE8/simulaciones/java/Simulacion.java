import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.Locale;
import java.util.Random;

public class Simulacion {
    private static final int SIZE = 10_000;
    private static final long SEED = 42;
    private static final double[] RATES = {0.5, 1.0, 2.0};

    private record Statistics(double mean, double variance) {
        static Statistics of(double[] values) {
            double mean = Arrays.stream(values).average().orElseThrow();
            double variance = Arrays.stream(values)
                    .map(value -> (value - mean) * (value - mean)).average().orElseThrow();
            return new Statistics(mean, variance);
        }
    }

    private static double[] uniformSample() {
        Random random = new Random(SEED);
        double[] values = new double[SIZE];
        for (int i = 0; i < values.length; i++) {
            do {
                values[i] = random.nextDouble();
            } while (values[i] == 0);
        }
        return values;
    }

    private static double percentError(double observed, double expected) {
        return 100 * Math.abs(observed - expected) / expected;
    }

    private static void printStatistics(double[] uniforms, double[][] samples, Distribucion.Exponential[] distributions) {
        Statistics uniform = Statistics.of(uniforms);
        System.out.printf("Muestra uniforme: %d%n", uniforms.length);
        System.out.printf(Locale.ROOT, "Uniforme: %.8f %.8f%n", uniform.mean(), uniform.variance());
        double[] baseline = samples[0];
        System.out.printf("Muestra exponencial (lambda=0.5): %d%n", baseline.length);
        System.out.println("Primeros 10 pares (U, X):");
        for (int i = 0; i < 10; i++) {
            System.out.printf(Locale.ROOT, "%.12f %.12f%n", uniforms[i], baseline[i]);
        }
        System.out.println("lambda media_exp media_teo error_media_% var_exp var_teo error_var_%");
        for (int i = 0; i < samples.length; i++) {
            var distribution = distributions[i];
            Statistics observed = Statistics.of(samples[i]);
            double expectedMean = distribution.mean();
            double expectedVariance = distribution.variance();
            System.out.printf(Locale.ROOT, "%.1f %.8f %.8f %.8f %.8f %.8f %.8f%n",
                    distribution.rate(), observed.mean(), expectedMean, percentError(observed.mean(), expectedMean),
                    observed.variance(), expectedVariance, percentError(observed.variance(), expectedVariance));
        }
    }

    public static void main(String[] args) throws IOException {
        Path output = Path.of(args.length == 0 ? "graficos-java" : args[0]);
        Files.createDirectories(output);
        double[] uniforms = new Distribucion.Uniform().sample(uniformSample());
        var distributions = Arrays.stream(RATES).mapToObj(Distribucion.Exponential::new)
                .toArray(Distribucion.Exponential[]::new);
        var samples = new double[distributions.length][];
        var series = new GraficoSvg.Series[distributions.length];
        for (int i = 0; i < distributions.length; i++) {
            var distribution = distributions[i];
            samples[i] = distribution.sample(uniforms);
            String label = String.format(Locale.ROOT, "λ = %.1f", distribution.rate());
            series[i] = new GraficoSvg.Series(samples[i], label, distribution);
        }
        printStatistics(uniforms, samples, distributions);
        double limit = Arrays.stream(samples[0]).max().orElseThrow();
        GraficoSvg.save(output.resolve("uniforme.svg"), "Histograma de la muestra uniforme", "U",
                1, new GraficoSvg.Series(uniforms, "Muestra uniforme", null));
        GraficoSvg.save(output.resolve("exponencial.svg"), "Histograma y densidad exponencial", "X",
                limit, series[0]);
        GraficoSvg.save(output.resolve("comparacion_lambda.svg"), "Comparación de tasas exponenciales", "X",
                limit, series);
    }
}
