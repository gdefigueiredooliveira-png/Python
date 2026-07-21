pessoas=int(input('Qual a quantidade de pessoas: '))
turma=[]
for i in range (pessoas):
    idade=int(input('Qual sua idade: '))
    turma.append(idade)
print(f"Média de idade da turma: {sum(turma)/pessoas}")
if 0<sum(turma)/pessoas<=25:
    print('A Turma é Jovem')
elif 26<=sum(turma)/pessoas<60:
    print ('A Turma é Adulta')
elif sum(turma)/pessoas>=60:
    print('A Turma é Idosa')