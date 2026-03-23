public class Ejercicio17 {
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

        System.out.print("Recorrido en espiral: ");

        int filaInicio = 0, filaFin = 3;
        int colInicio  = 0, colFin  = 3;

        while (filaInicio <= filaFin && colInicio <= colFin) {

            // Fila superior: izquierda a derecha
            for (int j = colInicio; j <= colFin; j++) {
                System.out.print(matriz[filaInicio][j] + " ");
            }
            filaInicio++;

            // Columna derecha: arriba a abajo
            for (int i = filaInicio; i <= filaFin; i++) {
                System.out.print(matriz[i][colFin] + " ");
            }
            colFin--;

            // Fila inferior: derecha a izquierda
            if (filaInicio <= filaFin) {
                for (int j = colFin; j >= colInicio; j--) {
                    System.out.print(matriz[filaFin][j] + " ");
                }
                filaFin--;
            }

            // Columna izquierda: abajo a arriba
            if (colInicio <= colFin) {
                for (int i = filaFin; i >= filaInicio; i--) {
                    System.out.print(matriz[i][colInicio] + " ");
                }
                colInicio++;
            }
        }
        System.out.println();
    }
}