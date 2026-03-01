# 05 – Manutenibilidade

## Problema no código ruim
- Uma única função faz tudo: parsing, validação, cálculo, persistência e notificação
- Trocar o banco de dados ou o provedor de e-mail exige editar a mesma função
- Qualquer alteração arrisca quebrar as demais responsabilidades
- Impossível testar cada etapa de forma isolada

## Por que o código bom é melhor
- Cada função tem **uma única responsabilidade** (SRP do SOLID)
- Para mudar o armazenamento, apenas `salvar_pedido` precisa ser alterada
- Para trocar o provedor de e-mail, apenas `notificar_cliente` é modificada
- A função `processar_pedido` age como **orquestrador** limpo e legível

## O que foi aplicado
- **Single Responsibility Principle (SRP)**
- **Separação em camadas**: parsing → validação → cálculo → persistência → notificação
- **`@dataclass`** para modelar o domínio (Pedido) de forma clara
- Cada função pode ser substituída, testada ou estendida independentemente