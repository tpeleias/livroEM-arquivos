def briot(coef, a):      # do maior grau ao menor
    linha = [coef[0]]
    for c in coef[1:]:
        linha.append(linha[-1] * a + c)
    return linha[:-1], linha[-1]     # quociente, resto

def direto(coef, a):     # potência por potência
    n = len(coef) - 1
    soma = 0
    mults = 0
    for k in range(n + 1):       # termo coef[k] * a^(n-k)
        termo = coef[k]
        for vez in range(n - k):
            termo = termo * a
            mults = mults + 1
        soma = soma + termo
    return soma, mults

P = [1, 0, -5, 3, 2]     # x^4 - 5x^2 + 3x + 2
Q, R = briot(P, -2)
print("quociente:", Q, " resto:", R)
print("multiplicações:", len(P) - 1)
print("direto:", direto(P, -2))
