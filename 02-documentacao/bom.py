"""
Módulo para cálculos geométricos de esferas.

Fornece funções para calcular área superficial e volume
de esferas dado o raio, e exibir um resumo formatado.
"""

import math


def calcular_area_superficial(raio: float) -> float:
    """
    Calcula a área superficial de uma esfera.

    Args:
        raio: O raio da esfera em unidades lineares (deve ser > 0).

    Returns:
        A área superficial em unidades quadradas.

    Raises:
        ValueError: Se o raio for menor ou igual a zero.

    Example:
        >>> calcular_area_superficial(5)
        314.1592653589793
    """
    if raio <= 0:
        raise ValueError(f"O raio deve ser positivo, recebido: {raio}")
    return 4 * math.pi * raio ** 2


def calcular_volume(raio: float) -> float:
    """
    Calcula o volume de uma esfera.

    Args:
        raio: O raio da esfera em unidades lineares (deve ser > 0).

    Returns:
        O volume em unidades cúbicas.

    Raises:
        ValueError: Se o raio for menor ou igual a zero.

    Example:
        >>> calcular_volume(5)
        523.5987755982988
    """
    if raio <= 0:
        raise ValueError(f"O raio deve ser positivo, recebido: {raio}")
    return (4 / 3) * math.pi * raio ** 3


def exibir_descricao_esfera(raio: float) -> None:
    """
    Exibe um resumo formatado das propriedades de uma esfera.

    Args:
        raio: O raio da esfera em unidades lineares.
    """
    area = calcular_area_superficial(raio)
    volume = calcular_volume(raio)
    print(f"Esfera (raio={raio}): área={area:.2f} | volume={volume:.2f}")


if __name__ == "__main__":
    exibir_descricao_esfera(5)
    exibir_descricao_esfera(10)