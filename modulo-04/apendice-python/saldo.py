# Saldo devedor de um financiamento, mês a mês.
saldo = 10000       # valor financiado, em reais
taxa = 0.02         # 2% ao mês
parcela = 945.63    # em reais
print("mês    juros   amort.     saldo")
for mes in range(1, 13):
    juros = saldo * taxa
    amort = parcela - juros     # amortização
    saldo = saldo - amort
    print(f"{mes:3}{juros:9.2f}{amort:9.2f}{saldo:10.2f}")
