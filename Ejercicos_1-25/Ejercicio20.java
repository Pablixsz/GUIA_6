public class Ejercicio20 {
    public static void main(String[] args) {
        int[][] matriz = {
            {1,  2,  3,  4},
            {5,  6,  7,  8},
            {9,  10, 11, 12},
            {13, 14, 15, 16}
        };

        System.out.println("Matriz original:");
        for (int i = 0; i < 4; i++) {
            for (int j = 0; j < 4; j++) System.out.print(matriz[i][j] + "\t");
            System.out.println();
        }

        // Invertir cada columna
        for (int j = 0; j < 4; j++) {
            int inicio = 0;
            int fin = 3;
            while (inicio < fin) {
                int temp = matriz[inicio][j];
                matriz[inicio][j] = matriz[fin][j];
                matriz[fin][j] = temp;
                inicio++;
                fin--;
            }
        }

        System.out.println("Matriz con columnas invertidas:");
        for (int i = 0; i < 4; i++) {
            for (int j = 0; j < 4; j++) System.out.print(matriz[i][j] + "\t");
            System.out.println();
        }
    }
}