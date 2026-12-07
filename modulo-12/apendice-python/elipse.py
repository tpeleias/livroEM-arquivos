from math import sqrt

def distancia(P, Q):
    return sqrt((Q[0] - P[0])**2 + (Q[1] - P[1])**2)

F1 = (-4, 0)             # focos
F2 = (4, 0)
soma = 10                # 2a
tol = 0.3
for i in range(15):      # y de 3,5 a -3,5
    y = 3.5 - 0.5 * i
    linha = ""
    for j in range(49):  # x de -6 a 6
        x = -6 + 0.25 * j
        P = (x, y)
        s = distancia(P, F1) + distancia(P, F2)
        if abs(s - soma) < tol:
            linha = linha + "#"
        else:
            linha = linha + "."
    print(linha)
