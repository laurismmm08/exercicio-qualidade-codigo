# 04 – Reutilização

## Problema no código ruim
- O mesmo bloco de código (loop + soma + média + print) é copiado 3 vezes
- Adicionar um quarto mês exige copiar e colar novamente
- Um bug no cálculo precisa ser corrigido em todos os lugares

## Por que o código bom é melhor
- A lógica existe em **um único lugar**: a função `gerar_relatorio_mensal`
- Adicionar novos meses é apenas inserir uma entrada no dicionário
- Correção de bugs e mudanças de formatação acontecem em um único ponto
- A função retorna dados estruturados, permitindo uso posterior

## O que foi aplicado
- **Princípio DRY** (Don't Repeat Yourself)
- **Extração de função** para encapsular lógica repetida
- **Dicionário** como estrutura de dados para mapear meses às suas vendas
- **List comprehension** para processar todos os meses de forma concisa