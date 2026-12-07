palavra = "PYTHON"
print(len(palavra), palavra[0], palavra[-1])
alfabeto = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
print(alfabeto.index("C"))      # posição, contando do 0
nova = ""
for letra in palavra:
    nova = letra + nova         # junta dois textos
print(nova)
total = 2 ** 64
print("algarismos:", len(str(total)))
