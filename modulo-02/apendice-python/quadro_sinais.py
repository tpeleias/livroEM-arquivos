# Quadro de sinais de (x + 2)/(x - 4).
# Cada fator ax + b vira o trio (nome, a, b).
numerador = [("x + 2", 1, 2)]
denominador = [("x - 4", 1, -4)]
fatores = numerador + denominador
zeros = []
for nome, a, b in fatores:
    if -b / a not in zeros:
        zeros.append(-b / a)  # zero do fator
zeros.sort()
testes = [zeros[0] - 1]      # um x por intervalo
for i in range(len(zeros) - 1):
    testes.append((zeros[i] + zeros[i + 1]) / 2)
testes.append(zeros[-1] + 1)
linha = "    x vale"
for x in testes:
    linha += f"{x:7g}"
print(linha)
produto = [1] * len(testes)  # um por coluna
for nome, a, b in fatores:
    linha = f"{nome:>10}"
    for j in range(len(testes)):
        valor = a * testes[j] + b
        produto[j] = produto[j] * valor
        linha += "      +" if valor > 0 else "      -"
    print(linha)
linha = " resultado"
for p in produto:
    linha += "      +" if p > 0 else "      -"
print(linha)
for nome, a, b in numerador:
    print(f"em x = {-b / a:g}: zero")
for nome, a, b in denominador:
    print(f"em x = {-b / a:g}: não existe")
