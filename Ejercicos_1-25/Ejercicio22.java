public class Ejercicio22 {
    public static void main(String[] args) {
        int[][] matriz = {
            {1, 2, 3},
            {4, 5, 6},
            {7, 8, 9}
        };

        int n = 3;
        int[][] rotada = new int[n][n];

        // Rotar 90 grados horario: rotada[j][n-1-i] = matriz[i][j]
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                rotada[j][n - 1 - i] = matriz[i][j];
            }
        }

        System.out.println("Matriz original:");
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) System.out.print(matriz[i][j] + " ");
            System.out.println();
        }

        System.out.println("Matriz rotada 90 grados (horario):");
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) System.out.print(rotada[i][j] + " ");
            System.out.println();
        }
    }
}