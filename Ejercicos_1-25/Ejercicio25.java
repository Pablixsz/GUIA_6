public class Ejercicio25 {
    public static void main(String[] args) {
        int[][] matriz = {
            {0, 1, 0},
            {1, 0, 0},
            {0, 0, 1}
        };

        int n = 3;
        boolean esPermutacion = true;

        // Cada fila debe tener exactamente un 1 y el resto 0s
        // Cada columna debe tener exactamente un 1 y el resto 0s

        // Verificar filas
        for (int i = 0; i < n; i++) {
            int suma = 0;
            for (int j = 0; j < n; j++) {
                suma += matriz[i][j];
            }
            if (suma != 1) {
                esPermutacion = false;
                break;
            }
        }

        // Verificar columnas
        if (esPermutacion) {
            for (int j = 0; j < n; j++) {
                int suma = 0;
                for (int i = 0; i < n; i++) {
                    suma += matriz[i][j];
                }
                if (suma != 1) {
                    esPermutacion = false;
                    break;
                }
            }
        }

        System.out.println("Matriz:");
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) System.out.print(matriz[i][j] + " ");
            System.out.println();
        }

        if (esPermutacion) {
            System.out.println("La matriz ES una matriz de permutacion.");
        } else {
            System.out.println("La matriz NO es una matriz de permutacion.");
        }
    }
}