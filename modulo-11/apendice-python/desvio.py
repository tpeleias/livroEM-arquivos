from math import sqrt

tempos = [1, 2, 2, 3, 3, 4, 4, 5, 6, 7, 13]  # em horas
n = len(tempos)
soma = 0
for t in tempos:
    soma = soma + t
media = soma / n
soma_q = 0            # soma dos quadrados dos desvios
for t in tempos:
    soma_q = soma_q + (t - media) ** 2
desvio = sqrt(soma_q / n)
print("média:", round(media, 2))
print("desvio padrão:", round(desvio, 2))
