import java.util.Arrays;

interface Distribucion {
    double inverse(double uniform);

    double density(double point);

    default double[] sample(double[] uniforms) {
        return Arrays.stream(uniforms).map(this::inverse).toArray();
    }

    record Uniform() implements Distribucion {
        public double inverse(double uniform) {
            return uniform;
        }

        public double density(double point) {
            return point >= 0 && point <= 1 ? 1 : 0;
        }
    }

    record Exponential(double rate) implements Distribucion {
        public Exponential {
            if (rate <= 0) {
                throw new IllegalArgumentException("La tasa debe ser mayor que cero.");
            }
        }

        public double inverse(double uniform) {
            return -Math.log1p(-uniform) / rate;
        }

        public double density(double point) {
            return point >= 0 ? rate * Math.exp(-rate * point) : 0;
        }

        double mean() {
            return 1 / rate;
        }

        double variance() {
            return 1 / (rate * rate);
        }
    }
}
