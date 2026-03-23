public class Ejercicio12 {
    public static void main(String[] args) {
        int[][] matriz = {
            {1, 2, 3},
            {4, 5, 6},
            {7, 8, 9}
        };

        int escalar = 3;

        System.out.println("Matriz original:");
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) System.out.print(matriz[i][j] + " ");
            System.out.println();
        }

        System.out.println("Escalar: " + escalar);

        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                matriz[i][j] = matriz[i][j] * escalar;
            }
        }

        System.out.println("Matriz multiplicada por " + escalar + ":");
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) System.out.print(matriz[i][j] + " ");
            System.out.println();
        }
    }
}