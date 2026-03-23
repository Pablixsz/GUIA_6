# 33. Caracol desde el centro (simplificado)
def caracol(n):
    m = [[0]*n for _ in range(n)]
    x = y = n//2
    dx = [0,1,0,-1]
    dy = [1,0,-1,0]
    paso = 1
    num = 1
    while num <= n*n:
        for d in range(4):
            for _ in range(paso):
                if 0 <= x < n and 0 <= y < n:
                    m[x][y] = num
                    num += 1
                x += dx[d]
                y += dy[d]
            if d % 2 == 1:
                paso += 1
    return m
