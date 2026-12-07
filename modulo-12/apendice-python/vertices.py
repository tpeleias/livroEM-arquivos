def lucro(v):
    x, y = v             # cestas simples e completas
    return 30 * x + 40 * y           # em reais

vertices = [(0, 0), (20, 0), (10, 15), (0, 20)]
melhor = vertices[0]
for v in vertices:
    print(v, lucro(v))
    if lucro(v) > lucro(melhor):
        melhor = v
print("melhor vértice:", melhor)
print("lucro:", lucro(melhor))
