import sqlite3

def criar_usuario(nome, senha):
    conn = sqlite3.connect("app.db")
    conn.execute("CREATE TABLE IF NOT EXISTS usuarios (nome TEXT, senha TEXT)")

    # SQL Injection: entrada do usuário concatenada diretamente na query
    query = f"INSERT INTO usuarios VALUES ('{nome}', '{senha}')"
    conn.execute(query)
    conn.commit()
    conn.close()

def autenticar(nome, senha):
    conn = sqlite3.connect("app.db")

    # SQL Injection na autenticação — vetor clássico de bypass
    query = f"SELECT * FROM usuarios WHERE nome='{nome}' AND senha='{senha}'"
    cursor = conn.execute(query)
    usuario = cursor.fetchone()
    conn.close()

    # Senha armazenada em texto puro (sem hash)
    return usuario is not None

# Ataque: nome = "admin' --" ignora a verificação de senha
criar_usuario("alice", "senha123")
print(autenticar("alice", "senha123"))           # True
print(autenticar("admin' --", "qualquer_coisa")) # True (bypass!)