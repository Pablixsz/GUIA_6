# 50. A* (simplificado)
import heapq
def a_star(grid, start, goal):
    filas, cols = len(grid), len(grid[0])
    def h(a,b): return abs(a[0]-b[0])+abs(a[1]-b[1])
    pq=[(0,start)]
    cost={start:0}
    while pq:
        _,cur=heapq.heappop(pq)
        if cur==goal: return cost[cur]
        for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx,ny=cur[0]+dx,cur[1]+dy
            if 0<=nx<filas and 0<=ny<cols and grid[nx][ny]==0:
                new_cost=cost[cur]+1
                if (nx,ny) not in cost or new_cost<cost[(nx,ny)]:
                    cost[(nx,ny)]=new_cost
                    heapq.heappush(pq,(new_cost+h((nx,ny),goal),(nx,ny)))
    return -1
