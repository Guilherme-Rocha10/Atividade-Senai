#Questão 2
def calcular_desconto(produto,desconto):
    valor_desconto = produto * (desconto / 100)
    valor_final = produto - valor_desconto
    return valor_final

cont = 1
while cont < 4:
    produto = float(input(f"Digite o valor do {cont}º produto: "))
    desconto = float(input("Digite o valor do desconto que será aplicado: "))
    print(f"O valor final do produto será: {calcular_desconto(produto,desconto)}\n")
    cont += 1