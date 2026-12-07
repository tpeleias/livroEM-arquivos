P = (3, 4)              # um ponto do plano
x, y = P
print(P[0], P[1], x + y)
M = [[1, 2, 3],
     [4, 5, 6]]         # 2 linhas e 3 colunas
print(M[1][2])
for linha in M:
    print(linha, sum(linha))
pontos = [(0, 0), (3, 4), (6, 8)]
for x, y in pontos:
    print(x, y, (x ** 2 + y ** 2) ** 0.5)
