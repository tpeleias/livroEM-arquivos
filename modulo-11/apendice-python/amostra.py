import random

random.seed(2026)                 # repete o mesmo sorteio
restantes = list(range(1, 601))  # alunos 1 a 600
amostra = []
while len(amostra) < 10:
    i = random.randint(0, len(restantes) - 1)
    amostra.append(restantes.pop(i))  # sai da lista
amostra.sort()
print(amostra)
