alunos = ["Ana", "Bruno", "Caio", "Duda", "Elis"]
n = len(alunos)
total = 0
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            print(alunos[i], alunos[j], alunos[k])
            total = total + 1
print("Comissões de 3:", total)
