# 26. Verificar matriz de permutación
def es_permutacion(m):
    n = len(m)
    for fila in m:
        if sum(fila) != 1:
            return False
    for j in range(n):
        if sum(m[i][j] for i in range(n)) != 1:
            return False
    return True
