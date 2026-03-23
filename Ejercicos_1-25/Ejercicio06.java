public class Ejercicio06 {
    public static void main(String[] args) {
        int[][] matriz = {
            {3, 7, 2},
            {9, 1, 5},
            {4, 8, 6}
        };

        int minimo = matriz[0][0];

        for (int i = 0; i < matriz.length; i++) {
            for (int j = 0; j < matriz[i].length; j++) {
                if (matriz[i][j] < minimo) {
                    minimo = matriz[i][j];
                }
            }
        }

        System.out.println("Matriz:");
        for (int i = 0; i < matriz.length; i++) {
            for (int j = 0; j < matriz[i].length; j++) {
                System.out.print(matriz[i][j] + " ");
            }
            System.out.println();
        }

        System.out.println("Valor minimo: " + minimo);
    }
}