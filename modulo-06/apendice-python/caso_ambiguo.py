# Triângulo com dois lados (a e b) e o ângulo A,
# oposto ao lado a. Ângulos em graus.
import math
a, b, A = 4, 6, 30
sen_B = b * math.sin(math.radians(A)) / a
if sen_B > 1:
    print("nenhum triângulo")
else:
    B1 = math.degrees(math.asin(sen_B))
    for B in [B1, 180 - B1]:
        if A + B < 180:
            C = 180 - A - B
            print("B =", round(B, 1), " C =", round(C, 1))
