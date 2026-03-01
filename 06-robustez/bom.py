"""Funções utilitárias com tratamento de erros."""

from typing import Any


def dividir(dividendo: float, divisor: float) -> float:
    """
    Divide dois números com proteção contra divisão por zero.

    Raises:
        ValueError: Se o divisor for zero.
    """
    if divisor == 0:
        raise ValueError("O divisor não pode ser zero.")
    return dividendo / divisor


def buscar_elemento(lista: list, indice: int) -> Any:
    """
    Retorna o elemento na posição indicada com validação de índice.

    Raises:
        IndexError: Se o índice estiver fora do intervalo válido.
    """
    if not lista:
        raise IndexError("A lista está vazia.")
    if indice < 0 or indice >= len(lista):
        raise IndexError(
            f"Índice {indice} inválido para lista de tamanho {len(lista)}."
        )
    return lista[indice]


def converter_para_inteiro(valor: str) -> int | None:
    """
    Converte uma string para inteiro; retorna None se não for possível.

    Args:
        valor: String a ser convertida.

    Returns:
        Inteiro convertido ou None em caso de falha.
    """
    try:
        return int(valor)
    except (ValueError, TypeError):
        print(f"Aviso: '{valor}' não pode ser convertido para inteiro.")
        return None


if __name__ == "__main__":
    # Divisão
    try:
        print(dividir(10, 0))
    except ValueError as e:
        print(f"Erro de divisão: {e}")

    # Busca
    try:
        print(buscar_elemento([1, 2, 3], 10))
    except IndexError as e:
        print(f"Erro de índice: {e}")

    # Conversão
    resultado = converter_para_inteiro("abc")
    print(f"Resultado da conversão: {resultado}")

    print(converter_para_inteiro("42"))