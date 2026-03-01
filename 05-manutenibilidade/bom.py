"""
Processamento de pedidos com responsabilidades separadas.
Cada função possui uma única responsabilidade (SRP),
facilitando alterações, testes e substituição de partes isoladas.
"""

import json
from dataclasses import dataclass


@dataclass
class Pedido:
    produto: str
    quantidade: int
    preco: float
    email: str
    cliente_vip: bool = False


# ── 1. Parsing ──────────────────────────────────────────────────────────────

def parsear_pedido(pedido_json: str) -> Pedido:
    """Converte JSON em objeto Pedido."""
    dados = json.loads(pedido_json)
    return Pedido(**dados)


# ── 2. Validação ─────────────────────────────────────────────────────────────

def validar_pedido(pedido: Pedido) -> None:
    """Lança ValueError se o pedido tiver dados inválidos."""
    if not pedido.produto:
        raise ValueError("Produto ausente no pedido.")
    if pedido.quantidade <= 0:
        raise ValueError(f"Quantidade inválida: {pedido.quantidade}.")


# ── 3. Cálculo ───────────────────────────────────────────────────────────────

def calcular_total(pedido: Pedido) -> float:
    """Calcula o total aplicando descontos por volume e VIP."""
    subtotal = pedido.preco * pedido.quantidade
    desconto = 0.0

    if pedido.quantidade > 10:
        desconto += subtotal * 0.10
    if pedido.cliente_vip:
        desconto += subtotal * 0.05

    return subtotal - desconto


# ── 4. Persistência ──────────────────────────────────────────────────────────

def salvar_pedido(pedido: Pedido, total: float, caminho: str = "pedidos.txt") -> None:
    """Persiste o pedido em arquivo de texto."""
    with open(caminho, "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{pedido.produto},{total:.2f}\n")


# ── 5. Notificação ───────────────────────────────────────────────────────────

def notificar_cliente(pedido: Pedido, total: float) -> None:
    """Envia confirmação ao cliente (simulado)."""
    print(f"E-mail enviado para {pedido.email}: pedido R${total:.2f} confirmado.")


# ── 6. Orquestração ──────────────────────────────────────────────────────────

def processar_pedido(pedido_json: str) -> None:
    """Orquestra todo o fluxo de processamento de um pedido."""
    pedido = parsear_pedido(pedido_json)
    validar_pedido(pedido)
    total = calcular_total(pedido)
    salvar_pedido(pedido, total)
    notificar_cliente(pedido, total)


if __name__ == "__main__":
    exemplo = (
        '{"produto":"Notebook","quantidade":12,"preco":3000,'
        '"cliente_vip":true,"email":"laura@bem.com"}'
    )
    processar_pedido(exemplo)