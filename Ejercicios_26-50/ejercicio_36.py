# 36. Columna con menor suma
def col_min(m):
    cols = list(zip(*m))
    return min(range(len(cols)), key=lambda j: sum(cols[j]))
