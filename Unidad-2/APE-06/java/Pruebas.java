import java.io.IOException;
import java.io.PrintWriter;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.Locale;

/** APE-06: validación de un LCG con Chi-cuadrado y Kolmogorov-Smirnov. */
public class Pruebas {
    static final int N = 10_000, K = 10;
    static final double ALFA = 0.05;
    static final String[] NOMBRES = {"A", "B", "C", "D"};
    // semilla, a, c, m
    static final long[][] CONFIGS = {
        {12345L, 1664525L, 1013904223L, 1L << 32},
        {54321L, 1664525L, 1013904223L, 1L << 32},
        {7, 5, 3, 64},
        {1, 13, 0, 64}
    };

    static double lnGamma(double s) {
        // Aproximación de Lanczos
        double[] g = {76.18009172947146, -86.50532032941677, 24.01409824083091,
                -1.231739572450155, 0.1208650973866179e-2, -0.5395239384953e-5};
        double t = s + 5.5;
        t -= (s + 0.5) * Math.log(t);
        double suma = 1.000000000190015, y = s;
        for (double v : g) {
            suma += v / ++y;
        }
        return -t + Math.log(2.5066282746310005 * suma / s);
    }

    static double pChi(double chi2, int gl) {
        double s = gl / 2.0, x = chi2 / 2;
        if (x <= 0) return 1;
        double factor = Math.exp(-x + s * Math.log(x) - lnGamma(s));
        if (x < s + 1) {
            double termino = 1 / s, suma = termino;
            for (int i = 1; i < 1000; i++) {
                termino *= x / (s + i);
                suma += termino;
            }
            return Math.max(0, 1 - suma * factor);
        }
        double f = 0;
        for (int i = 200; i > 0; i--) {
            f = i * (s - i) / (x - s + 2 * i + 1 + f);
        }
        return factor / (x - s + 1 + f);
    }

    static double pKs(double d, int n) {
        double lam = (Math.sqrt(n) + 0.12 + 0.11 / Math.sqrt(n)) * d;
        if (lam < 0.2) return 1;
        double suma = 0;
        for (int j = 1; j <= 100; j++) {
            suma += (j % 2 == 1 ? 1 : -1) * Math.exp(-2.0 * j * j * lam * lam);
        }
        return Math.min(1, Math.max(0, 2 * suma));
    }

    static String decision(double p) {
        return p >= ALFA ? "No se rechaza H0" : "Se rechaza H0";
    }

    public static void main(String[] args) throws IOException {
        Locale.setDefault(Locale.US);
        Path datos = Path.of("datos");
        Files.createDirectories(datos);
        try (PrintWriter resumen = new PrintWriter(datos.resolve("resumen_java.csv").toFile())) {
            resumen.print("config,chi2,p_chi2,D,p_ks,distintos\n");
            for (int c = 0; c < CONFIGS.length; c++) {
                long x = CONFIGS[c][0], a = CONFIGS[c][1], inc = CONFIGS[c][2], m = CONFIGS[c][3];
                double[] u = new double[N];
                int[] obs = new int[K];
                try (PrintWriter csv = new PrintWriter(datos.resolve("java_" + NOMBRES[c] + ".csv").toFile())) {
                    csv.print("n,X,U\n");
                    for (int i = 0; i < N; i++) {
                        x = (a * x + inc) % m;
                        u[i] = (double) x / m;
                        obs[Math.min((int) (u[i] * K), K - 1)]++;
                        csv.printf("%d,%d,%.10f\n", i + 1, x, u[i]);
                    }
                }
                double esperada = (double) N / K, chi2 = 0;
                for (int o : obs) {
                    chi2 += (o - esperada) * (o - esperada) / esperada;
                }
                double[] orden = u.clone();
                Arrays.sort(orden);
                double d = 0;
                for (int i = 0; i < N; i++) {
                    d = Math.max(d, Math.max((i + 1.0) / N - orden[i], orden[i] - (double) i / N));
                }
                double p1 = pChi(chi2, K - 1), p2 = pKs(d, N);
                long distintos = Arrays.stream(u).distinct().count();

                System.out.println("\nConfiguración " + NOMBRES[c]);
                System.out.println("Observadas: " + Arrays.toString(obs) + " | Esperada: " + esperada);
                System.out.printf("Chi2 = %.4f, gl = %d, p = %.6f -> %s%n", chi2, K - 1, p1, decision(p1));
                System.out.printf("KS D = %.6f, p = %.6f -> %s%n", d, p2, decision(p2));
                resumen.printf("%s,%.6f,%.6f,%.6f,%.6f,%d\n", NOMBRES[c], chi2, p1, d, p2, distintos);
            }
        }
    }
}
