import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.Locale;

// SVG keeps plotting self-contained: Java needs no external library or display.
final class GraficoSvg {
    private GraficoSvg() {}

    private static final int BINS = 30, CURVE_STEPS = 200;

    record Series(double[] values, String label, Distribucion curve) {}
    private static final int LEFT = 72, TOP = 48, WIDTH = 550, HEIGHT = 260;
    private static final String[] COLORS = {"#2463a6", "#c25317", "#248052"};

    private static double[] densities(double[] values, double limit) {
        double[] bins = new double[BINS];
        double binWidth = limit / BINS;
        for (double value : values) {
            bins[Math.min((int) (value / binWidth), BINS - 1)]++;
        }
        for (int i = 0; i < bins.length; i++) {
            bins[i] /= values.length * binWidth;
        }
        return bins;
    }

    private static double y(double density, double ceiling) {
        return TOP + HEIGHT * (1 - density / ceiling);
    }

    static void save(Path path, String title, String xlabel, double limit, Series... series)
            throws IOException {
        double[][] histograms = new double[series.length][];
        double maximum = 0;
        for (int i = 0; i < series.length; i++) {
            histograms[i] = densities(series[i].values(), limit);
            maximum = Math.max(maximum, Arrays.stream(histograms[i]).max().orElseThrow());
            if (series[i].curve() != null) {
                for (int step = 0; step <= CURVE_STEPS; step++) {
                    double point = limit * step / CURVE_STEPS;
                    maximum = Math.max(maximum, series[i].curve().density(point));
                }
            }
        }
        double ceiling = maximum * 1.12;
        StringBuilder svg = new StringBuilder();
        try (var text = new java.util.Formatter(svg, Locale.ROOT)) {
            text.format("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 850 375\">%n");
            text.format("<rect width=\"850\" height=\"375\" fill=\"white\"/>%n");
            text.format("<g font-family=\"sans-serif\" font-size=\"13\">%n");
            text.format("<text x=\"%d\" y=\"26\" font-size=\"18\">%s</text>%n", LEFT, title);
            text.format("<text x=\"%d\" y=\"352\">%s</text>%n", LEFT + WIDTH / 2, xlabel);
            text.format("<text transform=\"translate(18 205) rotate(-90)\">Densidad</text>%n");
            for (int i = 0; i <= 5; i++) {
                int x = LEFT + WIDTH * i / 5;
                double level = ceiling * i / 5;
                double lineY = y(level, ceiling);
                text.format("<path d=\"M%d %.2f h%d M%d %d v5\" stroke=\"#ccc\"/>%n",
                        LEFT, lineY, WIDTH, x, TOP + HEIGHT);
                text.format("<text x=\"%d\" y=\"%.2f\" text-anchor=\"end\">%.2f</text>%n",
                        LEFT - 7, lineY + 4, level);
                text.format("<text x=\"%d\" y=\"%d\" text-anchor=\"middle\">%.2f</text>%n",
                        x, TOP + HEIGHT + 20, limit * i / 5);
            }
            for (int i = 0; i < series.length; i++) {
                String color = COLORS[i];
                text.format("<path fill=\"none\" stroke=\"%s\" stroke-width=\"2\" d=\"M%d %d",
                        color, LEFT, TOP + HEIGHT);
                for (double density : histograms[i]) {
                    text.format(" V%.2f h%.6f", y(density, ceiling), (double) WIDTH / BINS);
                }
                text.format(" V%d\"/>%n", TOP + HEIGHT);
                Distribucion curve = series[i].curve();
                if (curve == null) {
                    text.format("<text x=\"640\" y=\"65\" fill=\"%s\">%s</text>%n", color, series[i].label());
                    continue;
                }
                text.format("<polyline fill=\"none\" stroke=\"%s\" stroke-width=\"2\" stroke-dasharray=\"5 4\" points=\"", color);
                for (int step = 0; step <= CURVE_STEPS; step++) {
                    double fraction = step / (double) CURVE_STEPS;
                    double density = curve.density(limit * fraction);
                    text.format("%.2f,%.2f ", LEFT + WIDTH * fraction, y(density, ceiling));
                }
                text.format("\"/>%n<text x=\"640\" y=\"%d\" fill=\"%s\">Muestra / teoría (%s)</text>%n",
                        65 + 20 * i, color, series[i].label());
            }
            if (series[0].curve() != null) {
                text.format("<text x=\"640\" y=\"%d\">Teoría: línea discontinua</text>%n", 65 + 20 * series.length);
            }
            text.format("</g>%n</svg>%n");
        }
        Files.writeString(path, svg);
    }
}
