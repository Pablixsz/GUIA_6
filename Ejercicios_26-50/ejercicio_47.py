# 47. Caminos posibles
def caminos(m):
    filas, cols = len(m), len(m[0])
    dp=[[0]*cols for _ in range(filas)]
    dp[0][0]=1
    for i in range(filas):
        for j in range(cols):
            if i>0: dp[i][j]+=dp[i-1][j]
            if j>0: dp[i][j]+=dp[i][j-1]
    return dp[-1][-1]
