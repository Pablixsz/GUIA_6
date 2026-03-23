import java.util.Scanner;

public class Ejercicio15 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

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

        System.out.print("Ingrese el numero de fila a imprimir (0 a 3): ");
        int fila = sc.nextInt();

        System.out.print("Elementos de la fila " + fila + ": ");
        for (int j = 0; j < 4; j++) {
            System.out.print(matriz[fila][j] + " ");
        }
        System.out.println();
    }
}