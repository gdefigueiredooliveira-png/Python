nome=[]
nota1=[]
nota2=[]
turma=[]
indice=[nome,nota1,nota2,turma]
while True:
    while True:
     try:
        print('1- Cadastrar aluno\n2- Listar alunos\n3- Consultar situação individual\n4- Encerrar sistema')
        op=int(input('Escolha uma Opção: '))
        break
     except:
        print('Apenas Números!!')
    match op:
         case 1:
            print('\n      Cadastro do Aluno\n')
            while True:
                try:
                    qnt=int(input("Quantos Alunos deseja Cadastrar? "))
                    break
                except:
                    print('Apenas Números!!')
            for i in range(qnt):
                i+=1
                print(' ALUNO ',i)
                aluno=input('Nome do Aluno: ')
                nome.append(aluno)
                tm_aluno=(input('Turma: '))
                turma.append(tm_aluno)
                while True:
                    try:
                        nt1_aluno=float(input('Nota P1:'))
                        if 0<= nt1_aluno <=10:
                         break
                        else:
                         print('Apenas Números de 0 a 10!!')
                    except ValueError:
                        print('Apenas Números!!')
                while True:
                    try:
                        nt2_aluno=float(input('Nota P2:'))
                        if 0<= nt2_aluno <=10:
                         break
                        else:
                         print('Apenas Números de 0 a 10!!')
                    except ValueError:
                        print('Apenas Números!!')
                nota1.append(nt1_aluno)
                nota2.append(nt2_aluno)
                print('Aluno Cadastrado!!')
         case 2:
            print('\n     Lista de Aluno\n')
            for i in nome:
                print('Nome: ',i,'\n')
         case 3:
          print('\n       Consulta Individual\n')
          consulta=input('Nome para consulta: ')
          if consulta in nome:
             indice=nome.index(consulta)
             print('Nome: ',nome[indice])
             print('Turma: ',turma[indice])
             print('Nota P1: ',nota1[indice])
             print('Nota P2: ',nota2[indice])
             soma=nota1[indice]+nota2[indice]
             média=soma/2
             print('Média: ',média)
             if média >=7:
                print('Resultado: Aprovado\n')
             elif 5<=média<=6.9:
                print('Resultado: Recuperação\n') 
             elif média <5:
                print('Resultado: Reprovado\n')
         case 4:
          print('Saindo do Sistema...')
          break