/*
 * APE 007 - Estimacion de pi mediante Monte Carlo (Java).
 * Autor del entregable: Juan Calopino.
 * Generador y secuencia de consumo identicos a Python.
 */
import java.util.Locale;

public class MonteCarloPi {
    private static final long MODULO = 2_147_483_647L;
    private static final long MULTIPLICADOR = 16_807L;
    private static final long MODULO_FIRMA = 1_000_000_007L;

    static final class ParkMiller {
        private long estado;

        ParkMiller(long semilla) {
            if (semilla < 1 || semilla >= MODULO) {
                throw new IllegalArgumentException("Semilla fuera de rango: 1 a " + (MODULO - 1));
            }
            estado = semilla;
        }

        long siguienteEntero() {
            estado = (estado * MULTIPLICADOR) % MODULO;
            return estado;
        }

        double siguienteReal() {
            return siguienteEntero() / (double) MODULO;
        }
    }

    static final class Resultado {
        int n;
        long semilla;
        int dentro;
        double pi;
        double error;
        double tiempo;
        long[] control;
        long firmaCompleta;
    }

    static long firmaSecuencia(int n, long semilla) {
        ParkMiller rng = new ParkMiller(semilla);
        long firma = 0L;
        for (long i = 0; i < 2L * n; i++) {
            firma = (31L * firma + rng.siguienteEntero()) % MODULO_FIRMA;
        }
        return firma;
    }

    static Resultado estimarPi(int n, long semilla) {
        if (n <= 0) {
            throw new IllegalArgumentException("N debe ser mayor que cero.");
        }
        ParkMiller rng = new ParkMiller(semilla);
        int dentro = 0;
        long inicio = System.nanoTime();
        for (int i = 0; i < n; i++) {
            double x = rng.siguienteReal();
            double y = rng.siguienteReal();
            if (x * x + y * y <= 1.0) {
                dentro++;
            }
        }
        double segundos = (System.nanoTime() - inicio) / 1_000_000_000.0;
        Resultado r = new Resultado();
        r.n = n;
        r.semilla = semilla;
        r.dentro = dentro;
        r.pi = 4.0 * dentro / n;
        r.error = Math.abs(r.pi - Math.PI);
        r.tiempo = segundos;
        ParkMiller control = new ParkMiller(semilla);
        r.firmaCompleta = firmaSecuencia(n, semilla);
        r.control = new long[10];
        for (int i = 0; i < r.control.length; i++) {
            r.control[i] = control.siguienteEntero();
        }
        return r;
    }

    static String json(Resultado r) {
        StringBuilder sb = new StringBuilder();
        sb.append('{');
        sb.append("\"lenguaje\":\"Java\",");
        sb.append("\"n\":").append(r.n).append(',');
        sb.append("\"semilla\":").append(r.semilla).append(',');
        sb.append("\"puntos_dentro\":").append(r.dentro).append(',');
        sb.append("\"pi_estimado\":").append(Double.toString(r.pi)).append(',');
        sb.append("\"error_absoluto\":").append(Double.toString(r.error)).append(',');
        sb.append("\"tiempo_segundos\":").append(Double.toString(r.tiempo)).append(',');
        sb.append("\"firma_secuencia_completa\":").append(r.firmaCompleta).append(',');
        sb.append("\"muestra_control\":[");
        for (int i = 0; i < r.control.length; i++) {
            if (i > 0) sb.append(',');
            sb.append(r.control[i]);
        }
        sb.append("]}");
        return sb.toString();
    }

    public static void main(String[] args) {
        int n = 1000;
        long semilla = 42;
        boolean salidaJson = false;
        try {
            for (int i = 0; i < args.length; i++) {
                switch (args[i]) {
                    case "--n":
                        n = Integer.parseInt(args[++i]);
                        break;
                    case "--semilla":
                        semilla = Long.parseLong(args[++i]);
                        break;
                    case "--json":
                        salidaJson = true;
                        break;
                    default:
                        throw new IllegalArgumentException("Argumento desconocido: " + args[i]);
                }
            }
            Resultado r = estimarPi(n, semilla);
            if (salidaJson) {
                System.out.println(json(r));
            } else {
                System.out.printf(Locale.US,
                    "Monte Carlo - Java%nN: %,d | Semilla: %d | Dentro: %,d%n" +
                    "Pi estimado: %.12f%nError absoluto: %.12f%n" +
                    "Tiempo de simulacion: %.6f s%n",
                    r.n, r.semilla, r.dentro, r.pi, r.error, r.tiempo);
            }
        } catch (IllegalArgumentException | ArrayIndexOutOfBoundsException e) {
            System.err.println("Error: " + e.getMessage());
            System.err.println("Uso: java MonteCarloPi --n 1000 --semilla 42 [--json]");
            System.exit(2);
        }
    }
}
