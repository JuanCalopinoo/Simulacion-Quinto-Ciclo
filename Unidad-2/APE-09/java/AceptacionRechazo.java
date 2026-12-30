import java.util.Locale;
import java.util.Random;

/** APE-09: método de aceptación-rechazo de Von Neumann. */
public class AceptacionRechazo {
    public static void main(String[] args) {
        Locale.setDefault(Locale.US);
        int[] tamanos = {1000, 5000, 10000};
        int[][] distribuciones = {{1, 2}, {2, 3}}; // {exponente k, M}
        Random rng = new Random(12345);
        for (int[] d : distribuciones) {
            int k = d[0], m = d[1];
            System.out.printf("%nf(x) = %d x^%d  (M = %d, eficiencia teórica %.2f %%)%n",
                    k + 1, k, m, 100.0 / m);
            System.out.printf("%6s %10s %11s %11s%n", "N", "Aceptados", "Rechazados", "Eficiencia");
            for (int n : tamanos) {
                int aceptados = 0;
                for (int i = 0; i < n; i++) {
                    double x = rng.nextDouble();
                    double u = rng.nextDouble();
                    if (u <= (k + 1) * Math.pow(x, k) / m) {
                        aceptados++;
                    }
                }
                System.out.printf("%6d %10d %11d %10.2f%%%n",
                        n, aceptados, n - aceptados, 100.0 * aceptados / n);
            }
        }
    }
}
