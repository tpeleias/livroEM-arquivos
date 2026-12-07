# Grãos no tabuleiro de xadrez: 1 na 1ª casa,
# e o dobro da anterior em cada casa seguinte.
graos = 1
total = 0
for casa in range(1, 65):
    total = total + graos
    graos = graos * 2
print("total de grãos:", total)
print("algarismos:", len(str(total)))
