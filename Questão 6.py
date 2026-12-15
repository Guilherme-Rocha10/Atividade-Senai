#Questão 6
def calcular_frete(valor, sigla):
    if valor >= 200:
        frete = 0
    elif sigla.lower() == "se":
        frete = 15.00
    elif sigla.lower() == "s" or sigla.lower() == "co": 
        frete = 20.00
    elif sigla.lower() == "ne" or sigla.lower() == "n":
        frete = 30.00
    return frete

valor = float(input("Digite o valor do produto: "))
sigla = input("Digite a sigla da sua região: ( SE|S|CO|NE|N ): ")

print(f"\nO valor do frete será R$:{calcular_frete(valor, sigla):.2f}\n")