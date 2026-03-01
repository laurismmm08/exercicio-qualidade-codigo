# Relatório de vendas de janeiro
vendas_janeiro = [100, 200, 300, 400]
total_janeiro = 0
for v in vendas_janeiro:
    total_janeiro += v
media_janeiro = total_janeiro / len(vendas_janeiro)
print(f"Janeiro  → Total: {total_janeiro}, Média: {media_janeiro:.2f}")

# Relatório de vendas de fevereiro
vendas_fevereiro = [150, 250, 50, 500]
total_fevereiro = 0
for v in vendas_fevereiro:
    total_fevereiro += v
media_fevereiro = total_fevereiro / len(vendas_fevereiro)
print(f"Fevereiro → Total: {total_fevereiro}, Média: {media_fevereiro:.2f}")

# Relatório de vendas de março
vendas_marco = [80, 320, 440, 160]
total_marco = 0
for v in vendas_marco:
    total_marco += v
media_marco = total_marco / len(vendas_marco)
print(f"Março    → Total: {total_marco}, Média: {media_marco:.2f}")