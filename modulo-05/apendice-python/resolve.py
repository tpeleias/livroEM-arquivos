# Resolver o triângulo ABC, retângulo em C, a partir de dois dados.
# Lados em cm, ângulo em graus; 0 quer dizer "desconhecido".
import math
a = 0     # cateto BC, oposto ao ângulo A
b = 8     # cateto AC, adjacente ao ângulo A
c = 0     # hipotenusa AB
A = 35    # ângulo agudo em A
if A > 0:                            # um ângulo e um lado
    r = math.radians(A)
    if a > 0:
        b = a / math.tan(r)
        c = a / math.sin(r)
    elif b > 0:
        a = b * math.tan(r)
        c = b / math.cos(r)
    else:
        a = c * math.sin(r)
        b = c * math.cos(r)
else:                                # dois lados
    if c == 0:
        c = math.sqrt(a ** 2 + b ** 2)
    elif a == 0:
        a = math.sqrt(c ** 2 - b ** 2)
    else:
        b = math.sqrt(c ** 2 - a ** 2)
    A = math.degrees(math.atan(a / b))
B = 90 - A
print(f"BC = {a:.2f}   AC = {b:.2f}   AB = {c:.2f}")
print(f"A = {A:.1f}°   B = {B:.1f}°   C = 90°")
print(f"conferência: BC² + AC² = {a**2 + b**2:.2f} e AB² = {c**2:.2f}")
