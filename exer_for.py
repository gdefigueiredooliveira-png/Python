pao=float(input('Valor do pão: '))
p=pao
for i in range(1,51):
    print('----------------')
    print(i,f'-R${pao:.2f}')
    pao+=p