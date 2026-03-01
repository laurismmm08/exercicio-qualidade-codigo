# 06 – Robustez

## Problema no código ruim
- Nenhuma validação de entradas: divisão por zero, índice inválido e conversão inválida causam crashes
- Erros não tratados propagam exceções genéricas sem contexto útil
- O programa falha completamente em vez de lidar com o caso excepcional

## Por que o código bom é melhor
- Cada função valida suas entradas **antes** de executar a operação
- Exceções são lançadas com mensagens descritivas e contextuais
- `converter_para_inteiro` usa retorno `None` para erros recuperáveis (sem crash)
- O bloco `if __name__ == "__main__"` demonstra como capturar e reagir a cada erro

## O que foi aplicado
- **Validação de entradas** com guardas claras antes da lógica
- **Exceptions tipadas** (`ValueError`, `IndexError`) com mensagens informativas
- **`try/except`** apenas onde faz sentido — erros recuperáveis vs não recuperáveis
- **Retorno `None`** para falhas esperadas e toleráveis (padrão pythônico)