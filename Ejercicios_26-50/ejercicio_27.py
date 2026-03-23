# 27. Multiplicación de matrices
def multiplicar(a, b):
    if len(a[0]) != len(b):
        return None
    return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
