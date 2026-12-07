# Aproxima a raiz quadrada de n pela bisseção.
n = 2               # número cuja raiz queremos
a = 1.0             # 1² < 2: a raiz é maior que 1
b = 2.0             # 2² > 2: a raiz é menor que 2
passo = 0
while b - a >= 0.001:
    m = (a + b) / 2     # ponto médio do intervalo
    if m * m > n:
        b = m           # fica a metade da esquerda
    else:
        a = m           # fica a metade da direita
    passo = passo + 1
    print(passo, round(a, 6), round(b, 6))
print("raiz de", n, "≈", round((a + b) / 2, 4))
