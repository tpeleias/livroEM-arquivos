def tipo(A, B):          # Ax² + By² + Dx + Ey + F = 0
    if A == B:
        return "circunferência"
    if A * B > 0:
        return "elipse"
    if A * B < 0:
        return "hipérbole"
    return "parábola"

# coeficientes A e B das quatro curvas da investigação
for A, B in [(1, 1), (1, 4), (1, -4), (0, 1)]:
    print(A, B, tipo(A, B))
