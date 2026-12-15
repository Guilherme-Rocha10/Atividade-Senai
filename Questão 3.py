#Questão 3
nome = input("\nDigite o nome do aluno: ")

def calcular_media(aux):
    media = aux / 4
    if media < 4:
        print(f"\nO aluno {nome} foi reprovado! ")
    elif media < 5.9:
        print(f"\nO aluno {nome} está de recuperação! ")
    elif media >= 6:
        print(f"\nO aluno {nome} foi aprovado! ")
    print(f"Com uma media de: {media}")
    return media

cont = 1
aux = 0
while cont < 5: 
    nota = float(input(f"Digite a {cont}º nota do aluno: "))
    aux += nota
    cont += 1

calcular_media(aux)