def verificar_duplicatas(lista):
    duplicatas = []
    for i in range(len(lista)):
        for j in range(len(lista)):
            if i != j and lista[i] == lista[j]:
                if lista[i] not in duplicatas:
                    duplicatas.append(lista[i])
    return duplicatas

def buscar_elemento(lista, alvo):
    for item in lista:
        if item == alvo:
            return True
    return False

# O(n²) para duplicatas e O(n) para busca que poderia ser O(1)
dados = list(range(10_000))
print(verificar_duplicatas(dados + [1, 2, 3]))
print(buscar_elemento(dados, 9_999))