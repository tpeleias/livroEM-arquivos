# Matriz de transição: clientes das operadoras A e B, mês a mês.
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

T = [[0.9, 0.2],
     [0.1, 0.8]]       # coluna j: para onde vão os clientes de j
x = [[600], [400]]     # clientes de A e de B, em milhares
print("mês      A      B")
for mes in range(1, 13):
    x = produto(T, x)
    print(f"{mes:3}{x[0][0]:7.1f}{x[1][0]:7.1f}")
T2 = produto(T, T)
print("T² =", [[round(t, 2) for t in linha] for linha in T2])
