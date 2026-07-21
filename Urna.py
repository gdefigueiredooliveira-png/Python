voto=0
cont1=0
cont2=0
cont3=0
cont4=0
cont5=0
cont6=0
for voto in range (30):
   print('Cadidato 1- Gabriel\nCadidato 2- Emanuel\nCadidato 3- Cláudio\nCadidato 4- Matheus')
   voto=int(input('Vote: '))
   if voto == 1:
         cont1+=1
   elif voto == 2:
         cont2+=1
   elif voto == 3:
         cont3+=1
   elif voto == 4:
         cont4+=1
   elif voto > 4:
         cont5+=1
   elif voto==0:
         cont6+=1
soma=cont1+cont2+cont3+cont4+cont5+cont6
print('Votos para Gabriel: ',cont1)
print('Votos para Emanuel: ',cont2)
print('Votos para Cláudio: ',cont3)
print('Votos para Matheus: ',cont4)
print('Votos nulos: ',cont5)
print('Votos em branco: ',cont6)
print('Total de votos: ',soma)
print('Ganhador: ',end='')
if cont1 > cont2 and cont1 > cont3 and cont1 > cont4:
    print('Gabriel')
elif cont2 > cont1 and cont2 > cont3 and cont2 > cont4:
    print('Emanuel')
elif cont3 > cont1 and cont3 > cont2 and cont3 > cont4:
    print('Cláudio')
elif cont4 > cont1 and cont4 > cont2 and cont4 > cont3:
    print('Matheus')
else:
    print('Empate')
