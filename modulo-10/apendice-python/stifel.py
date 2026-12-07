linha = [1]                    # linha 0 do triângulo
print(0, linha)
for n in range(1, 11):
    nova = [1]
    for k in range(1, n):
        nova.append(linha[k - 1] + linha[k])   # Stifel
    nova.append(1)
    linha = nova
    print(n, linha)
