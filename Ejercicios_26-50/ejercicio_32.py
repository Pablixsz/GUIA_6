# 32. Submatriz más grande de 1s
def max_ones(m):
    filas, cols = len(m), len(m[0])
    dp = [[0]*cols for _ in range(filas)]
    max_lado = 0
    for i in range(filas):
        for j in range(cols):
            if m[i][j] == 1:
                if i == 0 or j == 0:
                    dp[i][j] = 1
                else:
                    dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1
                max_lado = max(max_lado, dp[i][j])
    return max_lado
