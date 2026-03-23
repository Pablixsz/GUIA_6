# 48. Buscar patrón
def buscar(m, p):
    filas, cols = len(m), len(m[0])
    pf, pc = len(p), len(p[0])
    res=[]
    for i in range(filas-pf+1):
        for j in range(cols-pc+1):
            if all(m[i+x][j+y]==p[x][y] for x in range(pf) for y in range(pc)):
                res.append((i,j))
    return res
