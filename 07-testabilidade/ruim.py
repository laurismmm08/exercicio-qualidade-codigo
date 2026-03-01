import smtplib
import sqlite3
from datetime import datetime

def registrar_usuario(nome, email):
    # Conecta diretamente ao banco — não pode ser substituído em testes
    conn = sqlite3.connect("usuarios.db")
    conn.execute("CREATE TABLE IF NOT EXISTS usuarios (nome TEXT, email TEXT, data TEXT)")
    conn.execute(
        "INSERT INTO usuarios VALUES (?, ?, ?)",
        (nome, email, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()

    # Envia e-mail real — impossível mockar
    servidor = smtplib.SMTP("smtp.empresa.com", 587)
    servidor.sendmail("noreply@empresa.com", email, f"Bem-vindo, {nome}!")
    servidor.quit()

    return True

# Para testar esta função somos OBRIGADOS a ter banco e SMTP reais
registrar_usuario("Alice", "alice@exemplo.com")