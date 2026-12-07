# Primeira determinação positiva de arcos em graus.
for x in [1110, 720, -500, 405]:
    q = x // 360          # parte inteira para baixo
    resto = x - 360 * q
    print(x, "=", q, "* 360 +", resto)
