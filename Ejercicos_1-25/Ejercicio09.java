public class Ejercicio09 {
    public static void main(String[] args) {
        int[][] identidad = new int[5][5];

        for (int i = 0; i < 5; i++) {
            for (int j = 0; j < 5; j++) {
                if (i == j) {
                    identidad[i][j] = 1;
                } else {
                    identidad[i][j] = 0;
                }
            }
        }

        System.out.println("Matriz identidad 5x5:");
        for (int i = 0; i < 5; i++) {
            for (int j = 0; j < 5; j++) {
                System.out.print(identidad[i][j] + " ");
            }
            System.out.println();
        }
    }
}