# Raiz quadrada de n > 0, com a precisão escolhida.
n = 30
precisao = 0.0001
# 1ª parte: acha o inteiro a com a² ≤ n < (a + 1)²
a = 0
while (a + 1) * (a + 1) <= n:
    a = a + 1
b = a + 1
print("a raiz está entre", a, "e", b)
# 2ª parte: bisseção até o intervalo ser menor
# que a precisão
passos = 0
while b - a >= precisao:
    m = (a + b) / 2
    if m * m > n:
        b = m
    else:
        a = m
    passos = passos + 1
print("passos:", passos)
print("raiz de", n, "≈", round((a + b) / 2, 4))
