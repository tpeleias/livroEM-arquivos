# Ternos pitagóricos pela fórmula
# (p² - q², 2pq, p² + q²), com p > q > 0.
for p in range(2, 6):
    for q in range(1, p):
        b = p**2 - q**2
        c = 2 * p * q
        a = p**2 + q**2
        print(p, q, "->", b, c, a, b**2 + c**2 == a**2)
