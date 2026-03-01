"""
Testes automatizados para ServicoDeRegistro.

Demonstra como a injeção de dependência permite testar
a lógica sem banco de dados nem SMTP reais.
"""

import unittest
from bom import ServicoDeRegistro, Usuario


# ── Mocks ────────────────────────────────────────────────────────────────────

class RepositorioEmMemoria:
    """Repositório falso que armazena usuários em lista."""

    def __init__(self) -> None:
        self.usuarios_salvos: list[Usuario] = []

    def salvar(self, usuario: Usuario) -> None:
        self.usuarios_salvos.append(usuario)


class NotificadorFalso:
    """Notificador falso que registra chamadas."""

    def __init__(self) -> None:
        self.emails_enviados: list[str] = []

    def enviar_boas_vindas(self, usuario: Usuario) -> None:
        self.emails_enviados.append(usuario.email)


# ── Testes ───────────────────────────────────────────────────────────────────

class TestServicoDeRegistro(unittest.TestCase):

    def setUp(self) -> None:
        self.repositorio = RepositorioEmMemoria()
        self.notificador = NotificadorFalso()
        self.servico = ServicoDeRegistro(
            repositorio=self.repositorio,
            notificador=self.notificador,
        )

    def test_usuario_e_salvo_no_repositorio(self) -> None:
        self.servico.registrar("Alice", "alice@exemplo.com")
        self.assertEqual(len(self.repositorio.usuarios_salvos), 1)
        self.assertEqual(self.repositorio.usuarios_salvos[0].nome, "Alice")

    def test_email_de_boas_vindas_e_enviado(self) -> None:
        self.servico.registrar("Bob", "bob@exemplo.com")
        self.assertIn("bob@exemplo.com", self.notificador.emails_enviados)

    def test_retorna_objeto_usuario_correto(self) -> None:
        usuario = self.servico.registrar("Carol", "carol@exemplo.com")
        self.assertIsInstance(usuario, Usuario)
        self.assertEqual(usuario.email, "carol@exemplo.com")


if __name__ == "__main__":
    unittest.main()