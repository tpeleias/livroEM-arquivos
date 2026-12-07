# Escalonamento da matriz completa de um sistema 3x3.
from fractions import Fraction
S = [[1, 1, 1, 6],
     [2, -1, 1, 3],
     [1, 2, -1, 2]]
S = [[Fraction(x) for x in linha] for linha in S]
for k in range(3):                 # coluna do pivô
    for i in range(k + 1, 3):      # linhas abaixo dele
        fator = S[i][k] / S[k][k]
        for j in range(4):
            S[i][j] = S[i][j] - fator * S[k][j]
for linha in S:
    print([str(x) for x in linha])
z = S[2][3] / S[2][2]
y = (S[1][3] - S[1][2] * z) / S[1][1]
x = (S[0][3] - S[0][2] * z - S[0][1] * y) / S[0][0]
print("x =", x, " y =", y, " z =", z)
