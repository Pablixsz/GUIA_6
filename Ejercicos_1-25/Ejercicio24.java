public class Ejercicio24 {
    public static void main(String[] args) {
        int[][] matriz = {
            {1, 2, 3},
            {2, 5, 6},
            {3, 6, 9}
        };

        int n = 3;
        boolean simetrica = true;

        // Una matriz es simetrica si es igual a su transpuesta
        // es decir: matriz[i][j] == matriz[j][i] para todo i,j
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (matriz[i][j] != matriz[j][i]) {
                    simetrica = false;
                    break;
                }
            }
            if (!simetrica) break;
        }

        System.out.println("Matriz:");
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) System.out.print(matriz[i][j] + " ");
            System.out.println();
        }

        if (simetrica) {
            System.out.println("La matriz ES simetrica.");
        } else {
            System.out.println("La matriz NO es simetrica.");
        }
    }
}