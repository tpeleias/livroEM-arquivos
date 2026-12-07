# Soluções de sen x = k, em graus, de 0° a 720°.
import math
k = 0.5
x1 = math.degrees(math.asin(k))   # de -90° a 90°
x2 = 180 - x1                     # mesmo seno
for x in [x1, x2]:
    x = x - 360 * (x // 360)      # 1ª determinação
    for volta in range(2):
        print(round(x + 360 * volta, 4))
