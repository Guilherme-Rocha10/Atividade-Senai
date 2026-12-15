#Questão 4
def contar_vogais(texto):
    texto = texto.lower()
    return sum(1 for letra in texto if letra in "aeiou")

print(contar_vogais("Ola Mundo")) 
