import pyttsx3
ederson = pyttsx3.init()
mauricio = ederson.getProperty('voices')
for i, v in enumerate (mauricio):
    print(i, v.name)
ederson.setProperty('voice',mauricio[0].id)
ederson.say('Olá Ederson')
ederson.runAndWait()