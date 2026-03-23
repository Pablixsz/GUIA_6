import java.util.Scanner;

public class Ejercicio21 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int[][] matriz = {
            {3,  7,  2,  9},
            {1,  5,  8,  4},
            {6,  11, 14, 10},
            {13, 15, 12, 16}
        };

        System.out.println("Matriz:");
        for (int i = 0; i < 4; i++) {
            for (int j = 0; j < 4; j++) System.out.print(matriz[i][j] + "\t");
            System.out.println();
        }

        System.out.print("Ingrese el elemento a buscar: ");
        int elemento = sc.nextInt();

        boolean encontrado = false;

        for (int i = 0; i < 4; i++) {
            for (int j = 0; j < 4; j++) {
                if (matriz[i][j] == elemento) {
                    System.out.println("Elemento " + elemento + " encontrado en fila " + i + ", columna " + j);
                    encontrado = true;
                }
            }
        }

        if (!encontrado) {
            System.out.println("El elemento " + elemento + " no esta en la matriz.");
        }
    }
}