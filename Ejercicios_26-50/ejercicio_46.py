# 46. Serpiente diagonal
def serpiente(n):
    m=[[0]*n for _ in range(n)]
    num=1
    for d in range(2*n-1):
        for i in range(n):
            j=d-i
            if 0<=j<n:
                m[i][j]=num
                num+=1
    return m
