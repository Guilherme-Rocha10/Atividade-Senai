#Questão 5 
def filtrar_pares(numeros):
    return [numero for numero in numeros if numero % 2 == 0]

print(filtrar_pares([1, 4, 7, 10, 13, 16]))
