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
    print()
    print("\n     --- CONVERSOR ---\n")
    a = float(input("Digite o valor para coversão: "))
    print("\n[1] Celsius para Fahrenheit")
    print("[2] Km para Milhas")
    print("[3] Kg para Libras")
    print("[0] Sair")
    op = input("\nDigite sua opção: ")

