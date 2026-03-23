public class Ejercicio18 {
    public static void main(String[] args) {
        int[][] matriz = {
            {1,  2,  3,  4},
            {5,  6,  7,  8},
            {9,  10, 11, 12},
            {13, 14, 15, 16}
        };

        System.out.println("Matriz:");
        for (int i = 0; i < 4; i++) {
            for (int j = 0; j < 4; j++) System.out.print(matriz[i][j] + "\t");
            System.out.println();
        }

        System.out.print("Recorrido en zig-zag: ");

        for (int i = 0; i < 4; i++) {
            if (i % 2 == 0) {
                // Filas pares: izquierda a derecha
                for (int j = 0; j < 4; j++) {
                    System.out.print(matriz[i][j] + " ");
                }
            } else {
                // Filas impares: derecha a izquierda
                for (int j = 3; j >= 0; j--) {
                    System.out.print(matriz[i][j] + " ");
                }
            }
        }
        System.out.println();
    }
}