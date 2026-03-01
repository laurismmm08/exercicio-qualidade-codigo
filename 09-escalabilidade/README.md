# 09 – Escalabilidade

## Problema no código ruim
- Estado global (`tarefas = []`) impossibilita múltiplos workers sem conflito
- Dados são perdidos quando o processo termina (sem persistência)
- Para trocar para banco de dados, todo o código precisaria ser reescrito
- Não suporta operações concorrentes ou distribuídas

## Por que o código bom é melhor
- **Repositório intercambiável**: trocar `RepositorioEmMemoria` por `RepositorioRedis` ou `RepositorioPostgres` requer zero mudança no serviço
- **Sem estado global**: múltiplas instâncias de `FilaDeTarefas` operam de forma independente
- **IDs únicos (UUID)**: preparado para ambientes distribuídos sem colisão de IDs
- **`Enum` para status**: previne valores inválidos e facilita persistência

## O que foi aplicado
- **Padrão Repository** para abstrair o armazenamento
- **`Protocol`** como interface do repositório (substituível sem herança)
- **`uuid`** para geração de IDs globalmente únicos
- **`Enum`** para modelar o ciclo de vida da tarefa
- **Injeção de dependência** no construtor de `FilaDeTarefas`

## Como escalar para produção
Substitua `RepositorioEmMemoria` por uma implementação com Redis ou PostgreSQL:
```python
fila = FilaDeTarefas(repositorio=RepositorioRedis(url="redis://..."))
```
Nenhuma outra linha de código precisa mudar.