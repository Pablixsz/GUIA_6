# 41. Juego de la vida
def vida(m):
    filas, cols = len(m), len(m[0])
    res = [[0]*cols for _ in range(filas)]
    for i in range(filas):
        for j in range(cols):
            vivos = 0
            for dx in [-1,0,1]:
                for dy in [-1,0,1]:
                    if dx or dy:
                        ni,nj=i+dx,j+dy
                        if 0<=ni<filas and 0<=nj<cols:
                            vivos += m[ni][nj]
            if m[i][j]==1 and vivos in [2,3]:
                res[i][j]=1
            if m[i][j]==0 and vivos==3:
                res[i][j]=1
    return res
