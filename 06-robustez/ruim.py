def dividir(a, b):
    return a / b

def buscar_elemento(lista, indice):
    return lista[indice]

def converter_para_inteiro(valor):
    return int(valor)

# Exemplos que podem explodir silenciosamente
print(dividir(10, 0))               
print(buscar_elemento([1,2,3], 10))  
print(converter_para_inteiro("abc")) 