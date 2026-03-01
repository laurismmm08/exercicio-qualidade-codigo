# Exercício – Código de Má Qualidade vs Código de Qualidade

Cada pasta apresenta um par de arquivos (`ruim.py` / `bom.py`) e um `README.md` explicando os problemas identificados e as melhorias aplicadas.

---


## Estrutura do Repositório
```
exercicio-qualidade-codigo/
├── 01-legibilidade/
├── 02-documentacao/
├── 03-padronizacao/
├── 04-reutilizacao/
├── 05-manutenibilidade/
├── 06-robustez/
├── 07-testabilidade/
│   └── test_bom.py
├── 08-eficiencia/
├── 09-escalabilidade/
├── 10-seguranca/
└── README.md
```

---

## Critérios Abordados

| # | Critério | Conceito central |
|---|---|---|
| 01 | **Legibilidade** | Nomes significativos, list comprehension |
| 02 | **Documentação** | Docstrings Google Style, type hints |
| 03 | **Padronização** | PEP 8, `@dataclass`, nomenclatura consistente |
| 04 | **Reutilização** | Princípio DRY, extração de função |
| 05 | **Manutenibilidade** | SRP (Single Responsibility Principle) |
| 06 | **Robustez** | Validação de entradas, tratamento de exceções |
| 07 | **Testabilidade** | Injeção de dependência, mocks, `unittest` |
| 08 | **Eficiência** | Algoritmos O(n) vs O(n²), uso de `set` |
| 09 | **Escalabilidade** | Padrão Repository, Protocol, UUID |
| 10 | **Segurança** | Prepared statements, PBKDF2, validação |

---

## Como Executar
```bash
# Execute qualquer exemplo
python3 01-legibilidade/ruim.py
python3 01-legibilidade/bom.py

# Execute os testes automatizados
cd 07-testabilidade
python3 test_bom.py
```
