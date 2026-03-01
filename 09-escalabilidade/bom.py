"""
Fila de tarefas escalável com repositório intercambiável.
A separação entre domínio, repositório e serviço permite:
- Trocar armazenamento em memória por banco de dados sem alterar a lógica
- Adicionar múltiplos workers sem conflito de estado global
- Escalar horizontalmente substituindo apenas o repositório
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from enum import Enum
from typing import Protocol


# ── Domínio ──────────────────────────────────────────────────────────────────

class StatusTarefa(Enum):
    PENDENTE = "pendente"
    PROCESSANDO = "processando"
    CONCLUIDA = "concluida"


@dataclass
class Tarefa:
    descricao: str
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    status: StatusTarefa = StatusTarefa.PENDENTE


# ── Interface do repositório ─────────────────────────────────────────────────

class RepositorioDeTarefas(Protocol):
    """Contrato para qualquer backend de armazenamento de tarefas."""

    def salvar(self, tarefa: Tarefa) -> None: ...
    def atualizar(self, tarefa: Tarefa) -> None: ...
    def buscar_proxima_pendente(self) -> Tarefa | None: ...
    def listar_pendentes(self) -> list[Tarefa]: ...


# ── Implementação em memória ─────────────────────────────────────────────────

class RepositorioEmMemoria:
    """Armazena tarefas em memória — adequado para testes e protótipos."""

    def __init__(self) -> None:
        self._store: dict[str, Tarefa] = {}

    def salvar(self, tarefa: Tarefa) -> None:
        self._store[tarefa.id] = tarefa

    def atualizar(self, tarefa: Tarefa) -> None:
        self._store[tarefa.id] = tarefa

    def buscar_proxima_pendente(self) -> Tarefa | None:
        return next(
            (t for t in self._store.values() if t.status == StatusTarefa.PENDENTE),
            None,
        )

    def listar_pendentes(self) -> list[Tarefa]:
        return [t for t in self._store.values() if t.status == StatusTarefa.PENDENTE]


# ── Serviço ──────────────────────────────────────────────────────────────────

class FilaDeTarefas:
    """Gerencia tarefas usando o repositório injetado."""

    def __init__(self, repositorio: RepositorioDeTarefas) -> None:
        self._repo = repositorio

    def adicionar(self, descricao: str) -> Tarefa:
        tarefa = Tarefa(descricao=descricao)
        self._repo.salvar(tarefa)
        return tarefa

    def processar_proxima(self) -> Tarefa | None:
        tarefa = self._repo.buscar_proxima_pendente()
        if tarefa is None:
            print("Nenhuma tarefa pendente.")
            return None

        tarefa.status = StatusTarefa.PROCESSANDO
        self._repo.atualizar(tarefa)
        print(f"Processando [{tarefa.id[:8]}]: {tarefa.descricao}")

        tarefa.status = StatusTarefa.CONCLUIDA
        self._repo.atualizar(tarefa)
        return tarefa

    def listar_pendentes(self) -> list[Tarefa]:
        return self._repo.listar_pendentes()


if __name__ == "__main__":
    fila = FilaDeTarefas(repositorio=RepositorioEmMemoria())
    fila.adicionar("Enviar relatório")
    fila.adicionar("Processar pagamento")
    fila.processar_proxima()
    pendentes = fila.listar_pendentes()
    print(f"Pendentes restantes: {len(pendentes)}")
    for t in pendentes:
        print(f"  - {t.descricao}")