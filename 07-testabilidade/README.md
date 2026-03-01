# 07 – Testabilidade

## Problema no código ruim
- A função acessa diretamente `sqlite3` e `smtplib` — dependências fixas e não substituíveis
- Para executar qualquer teste é necessário um banco de dados real e um servidor SMTP
- Impossível testar cenários de erro sem infraestrutura real
- Um único teste pode criar efeitos colaterais (registros no banco, e-mails disparados)

## Por que o código bom é melhor
- As dependências são **injetadas** via construtor (Dependency Injection)
- `RepositorioEmMemoria` e `NotificadorFalso` substituem as implementações reais nos testes
- Os testes rodam sem nenhuma infraestrutura externa
- Cada comportamento é verificado de forma isolada e determinística

## O que foi aplicado
- **Injeção de Dependência (DI)**
- **Protocol** do Python para definir interfaces sem herança
- **Mocks/Stubs** implementados como classes simples em memória
- **`unittest`** com `setUp` para configuração limpa por teste
- **Separação** entre lógica de negócio e infraestrutura (banco/e-mail)

## ▶Como executar os testes
```bash
cd 07-testabilidade
python3 -m pytest test_bom.py -v
# ou sem pytest:
python3 test_bom.py
```