# Celsius para fahrenheit(c)
def transformar1(a):
    return a * 1.8 + 32

# Km para Milhas(km)
def transformar2(a):
    return a / 1.609344

# Kg para libras(kg)
def transformar3(a):
    return a * 2.20462

# Menu interativo
while True:
    print("-"*35)
    print("       === CONVERSOR ===\n")
    a = float(input("Digite o valor para coversão: "))
    print("\n[1] Celsius para Fahrenheit")
    print("[2] Km para Milhas")
    print("[3] Kg para Libras")
    print("[0] Sair")
    op = input("\nDigite sua opção: ")

# Opções
    if op == "1":
        print(f"\nO resultado da conversão é: {transformar1(a):.2f}")
    elif op == "2":
        print(f"\nO resultado da conversão é: {transformar2(a):.2f}")
    elif op == "3":
        print(f"\nO resultado da conversão é: {transformar3(a):.2f}")
    elif op == "0":
        print("Programa de conversão finalizando...\n")
        print("-"*35)
        break
    else:
        print("Você digitou uma opção inexistente!")