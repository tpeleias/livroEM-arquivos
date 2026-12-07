import random

random.seed(7)          # repete a mesma sequência
n = 10000               # número de lançamentos
conta = [0] * 13        # conta[s]: vezes da soma s
for i in range(n):
    s = random.randint(1, 6) + random.randint(1, 6)
    conta[s] = conta[s] + 1
for s in range(2, 13):
    casos = 6 - abs(s - 7)      # casos favoráveis em 36
    print(s, conta[s] / n, round(casos / 36, 4))
