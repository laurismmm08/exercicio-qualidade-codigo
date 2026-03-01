"""Geração de relatórios mensais de vendas."""


def gerar_relatorio_mensal(mes: str, vendas: list[float]) -> dict:
    """
    Calcula e exibe o relatório de vendas de um mês.

    Args:
        mes: Nome do mês.
        vendas: Lista de valores de vendas.

    Returns:
        Dicionário com total e média das vendas.
    """
    total = sum(vendas)
    media = total / len(vendas)
    print(f"{mes:<10} → Total: {total:.2f} | Média: {media:.2f}")
    return {"mes": mes, "total": total, "media": media}


if __name__ == "__main__":
    meses = {
        "Janeiro":   [100, 200, 300, 400],
        "Fevereiro": [150, 250,  50, 500],
        "Março":     [ 80, 320, 440, 160],
    }

    relatorios = [
        gerar_relatorio_mensal(mes, vendas)
        for mes, vendas in meses.items()
    ]