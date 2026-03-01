# 02 – Documentação

## Problema no código ruim
- Nenhum docstring de módulo, função ou parâmetro
- Sem indicação de unidades, tipos esperados ou possíveis erros
- Um novo desenvolvedor precisa ler a implementação para entender o uso

## Por que o código bom é melhor
- Docstring de módulo explica o propósito do arquivo
- Cada função possui docstring no formato Google Style com `Args`, `Returns`, `Raises` e `Example`
- Erros possíveis são documentados e lançados com mensagem descritiva
- Ferramentas de IDE e geração de docs funcionam corretamente

## O que foi aplicado
- **Docstrings** em módulos e funções
- **Google Style docstrings** com seções padronizadas
- **Type hints** nos parâmetros e retorno
- **`if __name__ == "__main__"`** para separar execução de definição
- Validação de entrada com `ValueError` documentado