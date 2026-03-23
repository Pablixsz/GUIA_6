public class Ejercicio14 {
    public static void main(String[] args) {
        int[][] matriz = {
            {1, 2, 3, 4},
            {5, 6, 7, 8},
            {9, 10, 11, 12},
            {13, 14, 15, 16}
        };

        int contadorImpares = 0;

        for (int i = 0; i < 4; i++) {
            for (int j = 0; j < 4; j++) {
                if (matriz[i][j] % 2 != 0) {
                    contadorImpares++;
                }
            }
        }

        System.out.println("Matriz:");
        for (int i = 0; i < 4; i++) {
            for (int j = 0; j < 4; j++) System.out.print(matriz[i][j] + "\t");
            System.out.println();
        }

        System.out.println("Numero de elementos impares: " + contadorImpares);
    }
}