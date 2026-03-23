# 40. Laberinto con backtracking
def resolver(m, x, y, fin, visit=None):
    if visit is None:
        visit=set()
    if (x,y)==fin:
        return True
    if (x,y) in visit or m[x][y]==1:
        return False
    visit.add((x,y))
    for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
        nx,ny=x+dx,y+dy
        if 0<=nx<len(m) and 0<=ny<len(m[0]):
            if resolver(m,nx,ny,fin,visit):
                return True
    return False
