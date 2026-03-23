# 49. Isla más larga
def isla_larga(m):
    visit=set()
    def dfs(i,j):
        if (i,j) in visit or i<0 or j<0 or i>=len(m) or j>=len(m[0]) or m[i][j]==0:
            return 0
        visit.add((i,j))
        return 1+max(dfs(i+1,j),dfs(i-1,j),dfs(i,j+1),dfs(i,j-1))
    return max(dfs(i,j) for i in range(len(m)) for j in range(len(m[0])) if m[i][j]==1)
