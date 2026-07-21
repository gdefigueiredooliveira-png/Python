agenda = {'CPF':{},'Nome':{},'Idade':{},'Telefone':{}}
while True:
    print('         MENU')
    print('1-Adcionar Dados\n2-Relatório a Base do CPF')
    while True:
        try:
          opcao=int(input('Escolha Uma Opção: '))
          break
        except:
           print('Opção Inválida')
    match opcao:
       case 1:
          while True:
             try:
              cpf=int(input('CPF: '))
              break
             except:
                print("CPF Inválido")
          agenda = ['CPF'] = cpf
          print(agenda)