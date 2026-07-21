# import pywhatkit
# numero_telefone = '+5567991257912'
# mensagem_telefone = 'teste 123'
# pywhatkit.sendwhatmsg_instantly(numero_telefone, mensagem_telefone)
# from faker import Faker
# fake = Faker ('pt_BR')
# print('Nome: ', fake.name())
# print('Email: ', fake.email())
# print('Endereço: ', fake.address())
# print('Telefone: ', fake.phone_number())
# print('CPF: ', fake.cpf())
# print('Data de Nascimento: ', fake.date_of_birth())
# print('Empresa: ', fake.company())
# print('Trabalho: ', fake.job())
# print('Cidade: ', fake.city())
# print('Estado: ', fake.state())
import pyttsx3

voz = pyttsx3.init()
vozes = voz.getProperty('voices')
voz.setProperty('voice',vozes[0].id)
voz.say("Olá, qual é o seu nome?")
voz.runAndWait()
nome = input("Nome: ")
voz = pyttsx3.init()
voz.say(f"{nome}, qual é a sua idade?")
idade = input("Idade: ")
voz.say(f"Você tem {idade} anos.")
for i, v in enumerate (vozes):
    print(i, v.name)