# 03 – Padronização

## Problema no código ruim
- Nome de classe em `snake_case` misturado com maiúsculas (`calculadora_De_Impostos`) — viola PEP 8
- Métodos com nomes inconsistentes: `calcINSS`, `CalcIR` (mistura camelCase e PascalCase)
- Falta de espaços ao redor de operadores e após vírgulas
- Sem `if __name__ == "__main__"` — código de execução no nível do módulo

## Por que o código bom é melhor
- Classe em `PascalCase` conforme PEP 8
- Métodos em `snake_case` consistente
- Espaçamento correto ao redor de operadores e parâmetros
- Uso de `@dataclass` elimina `__init__` boilerplate
- Bloco `if __name__ == "__main__"` protege o código de execução acidental

## O que foi aplicado
- **PEP 8** — guia de estilo oficial do Python
- **`@dataclass`** para classes com estado simples
- **Nomenclatura consistente** (PascalCase para classes, snake_case para métodos/variáveis)
- **Formatação uniforme** de argumentos e chamadas de função