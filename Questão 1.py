# Questão 1
def saudar():
    nome = input("\nDigite seu nome: ")
    horario = input("[Opcional] Digite o periodo do dia: ")
    print()
    print("="*80)
    if horario == "":
        horario = "dia"
    elif horario.lower == "dia" or horario == " tarde" or horario != "noite":
        horario = "dia"
        print("Não foi possivel reconhecer o periodo... \n[dia] será assumido como padrão.")
        print("="*80)
    return print(f"\nBom {horario}, {nome}!")

saudar()