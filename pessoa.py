class Pessoa:
    def __init__(self,altura,nome):
        self.altura = altura
        self.nome = nome
    
    def andar(self,passos):
        print('Estou andando', passos, ' Passos')
    def respirar(self,respirando):
        print('Estou respirando', respirando, ' Respirando')
    def soma(self,valor1,valor2):
        return valor1 + valor2
    def subtração(self,valor1,valor2):
        return valor1 - valor2
p1 = Pessoa (1.95,'Gabriel')
p2 = Pessoa (1.15,'Matheus')
p3 = Pessoa (1.15,'João')
print(p1.altura)
print(p1.nome)
print(p2.altura)
print(p2.nome)
print(p3.altura)
print(p3.nome)
p1.andar(1000)
p1.respirar(5)
p2.andar(500)
p2.respirar(10)
p3.andar(300)
p3.respirar(15)
print(p1.soma(10,5))
print(p1.subtração(10,5))
print(p2.soma(20,10))
print(p2.subtração(20,10))
print(p3.soma(30,15))
print(p3.subtração(30,15))