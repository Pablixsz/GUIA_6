# 28. Cuadrado mágico
def es_magico(m):
    n = len(m)
    suma = sum(m[0])
    for fila in m:
        if sum(fila) != suma:
            return False
    for j in range(n):
        if sum(m[i][j] for i in range(n)) != suma:
            return False
    if sum(m[i][i] for i in range(n)) != suma:
        return False
    if sum(m[i][n-i-1] for i in range(n)) != suma:
        return False
    return True
