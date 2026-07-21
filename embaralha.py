import random
def embaralha_palavra(palavra):
    letras = list(palavra.lower())
    random.shuffle(letras)
    return ''.join(letras)
texto = input('Digite uma Palavra: ')
print('Palavra embaralhada: ',embaralha_palavra(texto))