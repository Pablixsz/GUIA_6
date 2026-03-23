# 44. Matriz inversa (2x2)
def inversa(m):
    det = m[0][0]*m[1][1]-m[0][1]*m[1][0]
    if det==0:
        return None
    return [[m[1][1]/det, -m[0][1]/det],[-m[1][0]/det, m[0][0]/det]]
