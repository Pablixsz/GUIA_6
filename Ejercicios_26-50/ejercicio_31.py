# 31. Ordenar columnas
def ordenar_columnas(m):
    cols = list(zip(*m))
    cols = [sorted(col) for col in cols]
    return list(map(list, zip(*cols)))
