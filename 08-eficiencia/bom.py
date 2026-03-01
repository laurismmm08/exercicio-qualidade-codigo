"""
Algoritmos eficientes para detecção de duplicatas e busca.

Complexidade comparada:
  verificar_duplicatas: O(n²)  →  O(n)
  buscar_elemento:      O(n)   →  O(1)  (usando set)
"""

import time


def verificar_duplicatas(lista: list) -> list:
    """
    Retorna elementos duplicados em O(n) usando contagem por hash.

    Args:
        lista: Lista de elementos comparáveis.

    Returns:
        Lista de elementos que aparecem mais de uma vez.
    """
    vistos: set = set()
    duplicatas: set = set()
    for item in lista:
        if item in vistos:
            duplicatas.add(item)
        else:
            vistos.add(item)
    return list(duplicatas)


def buscar_elemento(conjunto: set, alvo) -> bool:
    """
    Verifica pertinência em O(1) usando lookup em set.

    Args:
        conjunto: Conjunto (set) de elementos.
        alvo: Elemento a ser buscado.

    Returns:
        True se o alvo estiver no conjunto.
    """
    return alvo in conjunto


if __name__ == "__main__":
    dados = list(range(10_000))
    dados_com_dups = dados + [1, 2, 3]

    # Benchmark duplicatas
    inicio = time.perf_counter()
    dups = verificar_duplicatas(dados_com_dups)
    print(f"Duplicatas encontradas: {sorted(dups)}")
    print(f"Tempo: {time.perf_counter() - inicio:.4f}s")

    # Busca via set
    conjunto = set(dados)
    print(buscar_elemento(conjunto, 9_999))   # True
    print(buscar_elemento(conjunto, 99_999))  # False