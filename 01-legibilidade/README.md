# 01 – Legibilidade

## Problema no código ruim
- Nome de função `f` não comunica nenhuma intenção
- Variáveis `r`, `x`, `l`, `i` são completamente sem significado
- Loop manual com `range(len(...))` quando não é necessário
- Difícil entender o que o código faz sem executá-lo

## Por que o código bom é melhor
- Nome `calcular_soma_quadrados_pares` descreve exatamente o que a função faz
- Variáveis `numeros`, `quadrados_dos_pares`, `resultado` são autodocumentadas
- Uso de list comprehension torna a intenção clara e concisa
- Type hints indicam os tipos esperados de entrada e saída

## O que foi aplicado
- **Nomes significativos** para funções e variáveis
- **Type hints** (PEP 484)
- **List comprehension** no lugar de loop imperativo
- **Função builtin `sum()`** no lugar de acumulador manual