public class Ejercicio01 {
    public static void main(String[] args) {
        int[][] matriz = new int[3][3];

        // En Java los enteros se inicializan en 0 por defecto
        // pero los asignamos explicitamente
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                matriz[i][j] = 0;
            }
        }

        System.out.println("Matriz 3x3 inicializada en 0:");
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                System.out.print(matriz[i][j] + " ");
            }
            System.out.println();
        }
    }
}