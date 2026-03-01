# Sistema de fila de tarefas totalmente em memória e acoplado
tarefas = []

def adicionar_tarefa(descricao):
    tarefas.append({"id": len(tarefas) + 1, "descricao": descricao, "status": "pendente"})

def processar_proxima():
    for t in tarefas:
        if t["status"] == "pendente":
            t["status"] = "processando"
            print(f"Processando: {t['descricao']}")
            t["status"] = "concluida"
            return
    print("Nenhuma tarefa pendente.")

def listar_pendentes():
    return [t for t in tarefas if t["status"] == "pendente"]

# Problemas: estado global, sem persistência, sem suporte a múltiplos workers
adicionar_tarefa("Enviar relatório")
adicionar_tarefa("Processar pagamento")
processar_proxima()
print(listar_pendentes())