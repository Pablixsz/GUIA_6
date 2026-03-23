# 34. Ruta más corta (BFS)
from collections import deque
def ruta(m, inicio, fin):
    filas, cols = len(m), len(m[0])
    q = deque([(inicio,0)])
    visit = set([inicio])
    dirs = [(1,0),(-1,0),(0,1),(0,-1)]
    while q:
        (x,y),d = q.popleft()
        if (x,y)==fin:
            return d
        for dx,dy in dirs:
            nx,ny = x+dx,y+dy
            if 0<=nx<filas and 0<=ny<cols and m[nx][ny]==0 and (nx,ny) not in visit:
                visit.add((nx,ny))
                q.append(((nx,ny),d+1))
    return -1
