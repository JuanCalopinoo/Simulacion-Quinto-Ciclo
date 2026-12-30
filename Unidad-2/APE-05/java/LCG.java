import java.io.IOException;
import java.io.PrintWriter;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Locale;

/** APE-05: Generador Congruencial Lineal (LCG) en Java. */
public class LCG {
    static final long A = 1664525L;
    static final long C = 1013904223L;
    static final long M = 1L << 32;
    static final long[] SEMILLAS = {12345L, 54321L};
    static final int N = 10_000;

    static long siguiente(long x) {
        // A < 2^21 y x < 2^32, por lo que A*x + C no desborda un long
        return (A * x + C) % M;
    }

    /** Cuenta los pasos hasta que reaparece la semilla. */
    static long periodo(long semilla) {
        long x = semilla, pasos = 0;
        do {
            x = siguiente(x);
            pasos++;
        } while (x != semilla);
        return pasos;
    }

    public static void main(String[] args) throws IOException {
        Path datos = Path.of("datos");
        Files.createDirectories(datos);
        for (long semilla : SEMILLAS) {
            System.out.printf("%nSemilla %d%n%3s %12s %14s%n", semilla, "n", "X(n)", "U(n)");
            try (PrintWriter csv = new PrintWriter(datos.resolve("java_" + semilla + ".csv").toFile())) {
                csv.print("n,X,U\n");
                long x = semilla;
                for (int n = 1; n <= N; n++) {
                    x = siguiente(x);
                    double u = (double) x / M;
                    csv.printf(Locale.US, "%d,%d,%.10f\n", n, x, u);
                    if (n <= 20) {
                        System.out.printf(Locale.US, "%3d %12d %14.10f%n", n, x, u);
                    }
                }
            }
        }
        if (args.length > 0 && args[0].equals("periodo")) {
            System.out.println("\nCalculando el período (puede tardar)...");
            System.out.println("Período medido: " + periodo(SEMILLAS[0]));
        }
    }
}
