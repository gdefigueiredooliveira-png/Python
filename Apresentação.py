import pyttsx3
ederson=pyttsx3.init()
mauricio=ederson.getProperty('voices')
ederson.setProperty('voice', mauricio[0].id)
mensagem='ABQHABHBVDJHBDHSBJHCBJDCBSAJCBJHBSHFCBHSABCKJHBKJHDABKJBFCKJBCJBCIJBCIKJBCIJHBCIBNIUDCSBIJDCNDXIJANBDIJBKJDNBAIKJDBIJBDIUJBDIUHBD'
ederson.say(mensagem)
ederson.runAndWait()
