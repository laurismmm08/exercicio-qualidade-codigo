# 10 – Segurança

## Problema no código ruim
- **SQL Injection**: entradas do usuário concatenadas diretamente na query SQL
  - `"admin' --"` ignora completamente a verificação de senha (bypass de autenticação)
- **Senha em texto claro**: armazenada sem hash — uma violação de banco expõe todas as senhas
- **Sem validação de entrada**: qualquer string é aceita como nome ou senha

## Por que o código bom é melhor
- **Prepared statements** (`?` como placeholder): o driver SQLite trata os parâmetros como dados, nunca como SQL
- **PBKDF2-HMAC-SHA256** com salt aleatório: mesmo que o banco vaze, as senhas não são recuperáveis
- **`hmac.compare_digest`**: previne timing attacks na comparação de hashes
- **Validação com regex** antes de qualquer operação de banco

## O que foi aplicado
- **Parameterized queries** (OWASP Top 10 – A03: Injection)
- **PBKDF2** com 260 mil iterações e salt de 32 bytes (recomendação OWASP 2024)
- **`hmac.compare_digest`** para comparação em tempo constante
- **Validação de entrada** com regex antes de tocar o banco
- **`UNIQUE` constraint** no banco para evitar usuários duplicados

## Demonstração do ataque

| Entrada                          | Código ruim | Código bom |
|----------------------------------|-------------|------------|
| `autenticar("admin' --", "x")`  | Acesso          | Negado  |
| `autenticar("alice", "errada")` | Negado           | Negado  |