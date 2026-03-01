def calcular_soma_quadrados_pares(numeros: list[int]) -> int:
    quadrados_dos_pares = [
        numero ** 2
        for numero in numeros
        if numero % 2 == 0
    ]
    return sum(quadrados_dos_pares)


numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
resultado = calcular_soma_quadrados_pares(numeros)
print(resultado)