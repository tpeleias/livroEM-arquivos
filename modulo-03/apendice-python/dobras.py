# Quantas dobras levam a pilha de papel até a Lua?
espessura = 0.1          # em milímetros
lua = 384000 * 1000000   # 384 000 km em milímetros
dobras = 0
while espessura < lua:
    espessura = espessura * 2
    dobras = dobras + 1
print(dobras, "dobras")
print("espessura:", round(espessura / 1000000), "km")
