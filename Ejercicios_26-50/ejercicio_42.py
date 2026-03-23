# 42. Sudoku (backtracking)
def es_valido(tab, r, c, num):
    for i in range(9):
        if tab[r][i]==num or tab[i][c]==num:
            return False
    br, bc = 3*(r//3), 3*(c//3)
    for i in range(3):
        for j in range(3):
            if tab[br+i][bc+j]==num:
                return False
    return True

def resolver(tab):
    for i in range(9):
        for j in range(9):
            if tab[i][j]==0:
                for num in range(1,10):
                    if es_valido(tab,i,j,num):
                        tab[i][j]=num
                        if resolver(tab):
                            return True
                        tab[i][j]=0
                return False
    return True
