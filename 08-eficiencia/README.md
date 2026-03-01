# 08 – Eficiência

## Problema no código ruim
- `verificar_duplicatas` usa dois loops aninhados → **O(n²)**: para 10 mil elementos = 100 milhões de comparações
- `buscar_elemento` percorre a lista inteira → **O(n)** quando poderia ser O(1)
- Uso de `list.append` dentro de loop para evitar duplicatas na saída — outro O(n) por chamada

## Por que o código bom é melhor
- `verificar_duplicatas` usa dois `set`s → **O(n)**: cada inserção e lookup é O(1) amortizado
- `buscar_elemento` opera sobre `set` → **O(1)** por lookup de hash
- Para n = 10.000: a versão ruim faz ~10⁸ operações; a boa faz ~10⁴

## O que foi aplicado
- **`set`** para lookup e deduplicação em O(1)/O(n)
- **Algoritmo de passagem única** no lugar de duplo loop
- **`time.perf_counter`** para demonstrar ganho real de performance
- Complexidade documentada no docstring do módulo