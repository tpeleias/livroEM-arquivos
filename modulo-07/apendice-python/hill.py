# Cifra de Hill: codificar e decodificar com matrizes.
def produto(A, B):
    # A: m linhas e n colunas; B: n linhas e p colunas.
    m, n, p = len(A), len(B), len(B[0])
    P = []
    for i in range(m):
        linha = []
        for j in range(p):
            soma = 0
            for k in range(n):
                soma = soma + A[i][k] * B[k][j]
            linha.append(soma)
        P.append(linha)
    return P

letras = " ABCDEFGHIJKLMNOPQRSTUVWXYZ"  # espaço = 0
texto = "MATRIZ"
M = [[], []]      # cada par de letras, uma coluna
for i in range(0, len(texto), 2):
    M[0].append(letras.index(texto[i]))
    M[1].append(letras.index(texto[i + 1]))
C = [[2, 1], [5, 3]]           # matriz-código
inversa = [[3, -1], [-5, 2]]   # inversa de C
E = produto(C, M)
print("mensagem:", M)
print("codificada:", E)
D = produto(inversa, E)
print("decodificada:", D)
