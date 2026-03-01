"""
Autenticação segura com prepared statements e hashing de senhas.
Práticas aplicadas:
- Parameterized queries (eliminam SQL Injection)
- PBKDF2 para hashing de senhas com salt automático
- Validação de entradas antes de qualquer operação
"""

import hashlib
import hmac
import os
import re
import sqlite3


# ── Configuração ─────────────────────────────────────────────────────────────

DB_PATH = "app_seguro.db"
ITERATIONS = 260_000


def _hash_senha(senha: str) -> str:
    """
    Gera hash seguro da senha usando PBKDF2-HMAC-SHA256 com salt aleatório.

    Returns:
        String no formato 'salt_hex:hash_hex' para armazenamento.
    """
    salt = os.urandom(32)
    chave = hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, ITERATIONS)
    return f"{salt.hex()}:{chave.hex()}"


def _verificar_senha(senha: str, hash_armazenado: str) -> bool:
    """Verifica senha contra hash armazenado usando comparação em tempo constante."""
    salt_hex, hash_hex = hash_armazenado.split(":")
    salt = bytes.fromhex(salt_hex)
    chave_esperada = bytes.fromhex(hash_hex)
    chave_calculada = hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, ITERATIONS)
    return hmac.compare_digest(chave_calculada, chave_esperada)


def _validar_nome(nome: str) -> None:
    """Valida que o nome contém apenas caracteres permitidos."""
    if not re.fullmatch(r"[A-Za-z0-9_.\-]{3,50}", nome):
        raise ValueError(
            "Nome deve ter 3–50 caracteres alfanuméricos, '.', '-' ou '_'."
        )


def _obter_conexao() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute(
        "CREATE TABLE IF NOT EXISTS usuarios "
        "(id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT UNIQUE, senha_hash TEXT)"
    )
    return conn


# ── Operações ─────────────────────────────────────────────────────────────────

def criar_usuario(nome: str, senha: str) -> None:
    """
    Cria um novo usuário com senha hasheada.

    Args:
        nome: Nome de usuário (3–50 chars alfanuméricos).
        senha: Senha em texto claro (será hasheada antes de armazenar).

    Raises:
        ValueError: Se o nome for inválido.
        sqlite3.IntegrityError: Se o nome já existir.
    """
    _validar_nome(nome)
    if len(senha) < 8:
        raise ValueError("A senha deve ter ao menos 8 caracteres.")

    senha_hash = _hash_senha(senha)

    with _obter_conexao() as conn:
        # Prepared statement — parâmetros nunca são interpolados na query
        conn.execute(
            "INSERT INTO usuarios (nome, senha_hash) VALUES (?, ?)",
            (nome, senha_hash),
        )


def autenticar(nome: str, senha: str) -> bool:
    """
    Verifica as credenciais do usuário de forma segura.

    Returns:
        True se as credenciais forem válidas.
    """
    _validar_nome(nome)

    with _obter_conexao() as conn:
        # Prepared statement evita SQL Injection
        cursor = conn.execute(
            "SELECT senha_hash FROM usuarios WHERE nome = ?",
            (nome,),
        )
        row = cursor.fetchone()

    if row is None:
        return False

    return _verificar_senha(senha, row[0])


if __name__ == "__main__":
    criar_usuario("alice", "senha_segura_123")
    print(autenticar("alice", "senha_segura_123"))    # True
    print(autenticar("alice", "senha_errada"))        # False

    # Tentativa de SQL Injection — ignorada como literal pelo driver
    try:
        print(autenticar("admin' --", "qualquer"))    # False (não bypassa)
    except ValueError as e:
        print(f"Entrada rejeitada pela validação: {e}")