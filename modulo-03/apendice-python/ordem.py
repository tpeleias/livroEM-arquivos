# Parte inteira do logaritmo decimal por divisões
# sucessivas por 10.
x = 7000
divisoes = 0
while x >= 10:
    x = x / 10
    divisoes = divisoes + 1
print("parte inteira de log:", divisoes)
print("algarismos:", divisoes + 1)
