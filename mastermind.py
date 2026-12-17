
import random

lst = []
i = 0

while i < 5:
    lst = lst + [random.randint(1, 10)]
    i = i + 1

print('Hola campeón. Vamos a jugar.')
print('Déjame que piense ... hummm ... ya he elegido la lista de números')

while True:
    maximo = input('¿Cuantos intentos quieres tener? ')

    if maximo.isdigit() and int(maximo) > 0:
        maximo = int(maximo)
        break
    else:
        print('Introduce un numero entero positivo.')

intentos = 0

while intentos < maximo:
    entrada = input('Adivínala: ')

    if entrada == 'respuestas':
        print('Mi respuesta es: --- La solución es', lst)

    else:
        apuesta = []
        numero = ''
        valido = True

        if not entrada.startswith('[') or not entrada.endswith(']'):
            valido = False
        else:
            for caracter in entrada[1:-1]:
                if caracter.isdigit():
                    numero = numero + caracter

                elif caracter == ',':
                    if numero != '':
                        apuesta = apuesta + [int(numero)]
                        numero = ''
                    else:
                        valido = False

                elif caracter.isspace():
                    pass

                else:
                    valido = False

            if numero != '':
                apuesta = apuesta + [int(numero)]
            else:
                valido = False

        if valido and len(apuesta) == 5:
            i = 0

            while i < 5:
                if apuesta[i] < 1 or apuesta[i] > 10:
                    valido = False
                i = i + 1
        else:
            valido = False

        if not valido:
            print('Entrada incorrecta. Introduce 5 numeros entre 1 y 10.')

        else:
           
            intentos = intentos + 1
            respuesta = []
            i = 0

            while i < 5:
                if apuesta[i] == lst[i]:
                    respuesta = respuesta + [1]
                else:
                    respuesta = respuesta + [0]

                i = i + 1

            print('Mi respuesta es:', respuesta)

            if respuesta == [1, 1, 1, 1, 1]:
                print('Muy bien!!! Ganaste!!! Has usado', intentos, 'intentos.')
                break

            elif intentos == maximo:
                print('Se han agotado los intentos.')
                print('La IA ha ganado!!! La solucion era:', lst)

