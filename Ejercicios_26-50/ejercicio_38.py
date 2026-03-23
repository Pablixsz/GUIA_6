# 38. Intercambiar columnas
def swap_cols(m, i, j):
    for fila in m:
        fila[i], fila[j] = fila[j], fila[i]
    return m
