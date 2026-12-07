# Par ou impar
num = int(input("\nDigite um número inteiro: "))

if num % 2 == 0: 
    print(f"\nO número {num} é par.\n")
    print("-"*60)
elif num % 2 != 0:
    print(f"\nO número {num} é ímpar.\n")
    print("-"*60)

# Multiplos de 3 
for n in range(1, 51):
    if n % 3 == 0:
        print(n)

# Média de Notas
nota1 = int(input("\nDigite a primeira nota: "))
nota2 = int(input("Digite a segunda nota: "))
nota3 = int(input("Digite a terceira nota: "))
nota4 = int(input("Digite a quarta nota: "))

sum = (nota1 + nota2 + nota3 + nota4) / 4
print(sum)

if sum >= 7:
    print("Aprovado!\n")
elif sum >= 5:
    print("Recuperação!\n")
elif sum < 5:
    print("Reprovado!\n")