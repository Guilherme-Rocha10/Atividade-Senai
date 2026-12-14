# Função basica
def saudar(nome):
    print(f"Olá, {nome}!")

saudar("Ana")
saudar("Guilherme")
saudar("Elena")

# Funções em python
def estatisticas(nums):
    total = sum(nums)
    media = total / len(nums)
    return total, media

t, m = estatisticas([8, 9, 10])
print(f"\nTotal: {t}\nMédia: {m} ")

# Função (calculadora)
def soma(a, b):
    return a + b
def subtração(a, b):
    return a - b
def multiplicação(a, b):
    return a * b
def dividir(a, b):
    if b == 0:
        return "Erro: Não é possivel dividir por 0"
    return a / b

while True:
    print("\nOperações da CALCULADORA")
    op = input("escolha uma operação [+ - * /], ou [0] para sair: ")
    if op == "0": break
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))

    if op == "+":
        print(f"\nO resultado da operação [{a} + {b} = {soma(a,b)}]")
    elif op == "-":
        print(f"\nO resultado da operação [{a} - {b} = {subtração(a,b)}]")
    elif op == "*":
        print(f"\nO resultado da operação [{a} * {b} = {multiplicação(a,b)}]")
    elif op == "/":
        print(f"\nO resultado da operação [{a} / {b} = {dividir(a,b)}]")
    else:
        print("Erro: Digite uma operação das opções dentro dos colchetes") 