# 39. Suma de vecinos
def vecinos(m):
    filas, cols = len(m), len(m[0])
    res = [[0]*cols for _ in range(filas)]
    for i in range(filas):
        for j in range(cols):
            for dx in [-1,0,1]:
                for dy in [-1,0,1]:
                    ni, nj = i+dx, j+dy
                    if 0<=ni<filas and 0<=nj<cols:
                        res[i][j] += m[ni][nj]
    return res
