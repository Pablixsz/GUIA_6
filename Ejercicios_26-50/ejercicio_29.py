# 29. Submatriz de suma máxima (Kadane 2D simplificado)
def max_submatriz(m):
    filas, cols = len(m), len(m[0])
    max_sum = float('-inf')
    for i in range(filas):
        temp = [0]*cols
        for j in range(i, filas):
            for k in range(cols):
                temp[k] += m[j][k]
            s = 0
            for val in temp:
                s = max(val, s+val)
                max_sum = max(max_sum, s)
    return max_sum
