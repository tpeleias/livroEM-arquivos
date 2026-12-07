notas = [7, 5, 9, 6]
print(notas[0], notas[3], notas[-1])
print(len(notas), sum(notas), min(notas), max(notas))
notas.append(8)         # põe 8 no fim
notas.sort()            # ordem crescente
print(notas)
print(notas[1:3], notas[:2], notas[3:])
for x in notas:
    if x >= 7:
        print("nota", x, "ok")
