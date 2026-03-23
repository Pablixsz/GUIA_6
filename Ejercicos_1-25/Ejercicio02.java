public class Ejercicio02 {
    public static void main(String[] args) {
        int[][] matriz = new int[4][4];
        int numero = 1;

        for (int i = 0; i < 4; i++) {
            for (int j = 0; j < 4; j++) {
                matriz[i][j] = numero;
                numero++;
            }
        }

        System.out.println("Matriz 4x4 con numeros del 1 al 16:");
        for (int i = 0; i < 4; i++) {
            for (int j = 0; j < 4; j++) {
                System.out.print(matriz[i][j] + "\t");
            }
            System.out.println();
        }
    }
}