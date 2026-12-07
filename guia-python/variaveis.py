# Uma variável guarda um valor, que pode mudar.
preco = 12.5            # em reais
quantidade = 4
total = preco * quantidade
print("total:", total)
quantidade = quantidade + 1     # passa a valer 5
total = preco * quantidade
print("total:", total)
a, b = 3, 8             # duas variáveis de uma vez
a, b = b, a             # troca os valores
print(a, b)
