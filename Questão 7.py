#Questão 7
meta = 1000
valor = 0
semanas = 0

def atingir_meta(meta, valor, semanas):
    while valor < meta:
        aux = float(input("Qual será o valor dessa semana?\nValor: "))
        valor += aux
        semanas += 1
    print(f"\nForam nescessarias {semanas} semanas.")
    print(f"Valor atual na conta: {valor:.2f}")

atingir_meta(meta, valor, semanas)