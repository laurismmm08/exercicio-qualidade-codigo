"""
Registro de usuários com injeção de dependência.
As dependências (repositório e notificador) são abstraídas via
protocolos/interfaces, permitindo substituição por mocks em testes.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Protocol


# ── Domínio ──────────────────────────────────────────────────────────────────

@dataclass
class Usuario:
    nome: str
    email: str
    criado_em: str = ""

    def __post_init__(self) -> None:
        if not self.criado_em:
            self.criado_em = datetime.now().isoformat()


# ── Interfaces (Protocols) ───────────────────────────────────────────────────

class RepositorioUsuarios(Protocol):
    def salvar(self, usuario: Usuario) -> None: ...


class Notificador(Protocol):
    def enviar_boas_vindas(self, usuario: Usuario) -> None: ...


# ── Implementações reais ─────────────────────────────────────────────────────

class RepositorioSQLite:
    def salvar(self, usuario: Usuario) -> None:
        import sqlite3
        conn = sqlite3.connect("usuarios.db")
        conn.execute(
            "CREATE TABLE IF NOT EXISTS usuarios (nome TEXT, email TEXT, data TEXT)"
        )
        conn.execute(
            "INSERT INTO usuarios VALUES (?, ?, ?)",
            (usuario.nome, usuario.email, usuario.criado_em),
        )
        conn.commit()
        conn.close()


class NotificadorSMTP:
    def enviar_boas_vindas(self, usuario: Usuario) -> None:
        import smtplib
        servidor = smtplib.SMTP("smtp.empresa.com", 587)
        servidor.sendmail(
            "noreply@empresa.com",
            usuario.email,
            f"Bem-vindo, {usuario.nome}!",
        )
        servidor.quit()


# ── Serviço (injeção de dependência) ─────────────────────────────────────────

class ServicoDeRegistro:
    """Orquestra o registro de um usuário usando dependências injetadas."""

    def __init__(
        self,
        repositorio: RepositorioUsuarios,
        notificador: Notificador,
    ) -> None:
        self._repositorio = repositorio
        self._notificador = notificador

    def registrar(self, nome: str, email: str) -> Usuario:
        usuario = Usuario(nome=nome, email=email)
        self._repositorio.salvar(usuario)
        self._notificador.enviar_boas_vindas(usuario)
        return usuario


# ── Uso em produção ──────────────────────────────────────────────────────────

if __name__ == "__main__":
    servico = ServicoDeRegistro(
        repositorio=RepositorioSQLite(),
        notificador=NotificadorSMTP(),
    )
    servico.registrar("Alice", "alice@exemplo.com")