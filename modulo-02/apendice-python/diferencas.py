# Afim, quadrática ou nenhum dos dois? (carrinho)
t = [0, 1, 2, 3, 4, 5]          # tempo, em s
d = [0, 20, 81, 179, 322, 498]  # distância, em cm
d1 = []                         # de 1ª ordem
for i in range(1, len(d)):
    d1.append(d[i] - d[i - 1])
d2 = []                         # de 2ª ordem
for i in range(1, len(d1)):
    d2.append(d1[i] - d1[i - 1])
print("1ª ordem:", d1)
print("2ª ordem:", d2)
if min(d1) == max(d1):
    print("modelo afim")
elif min(d2) == max(d2):
    print("modelo quadrático")
else:
    print("nenhum dos dois exatamente")
media = sum(d2) / len(d2)
print("média da 2ª ordem:", media, " a ≈", media / 2)
for k in [19, 20, 21]:          # testa d = k·t²
    erro = 0
    for i in range(len(t)):
        erro = max(erro, abs(d[i] - k * t[i] ** 2))
    print(f"d = {k}t²: maior erro de {erro} cm")
