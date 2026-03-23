# 43. Determinante (recursivo)
def det(m):
    if len(m)==1:
        return m[0][0]
    res=0
    for c in range(len(m)):
        sub = [row[:c]+row[c+1:] for row in m[1:]]
        res += ((-1)**c)*m[0][c]*det(sub)
    return res
