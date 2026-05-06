import random  # Importamos la librería para generar números aleatorios

# Generamos un número aleatorio entre 1 y 100
numeroSecret = random.randint(1, 100)

# Variable para contar los intentos
intents = 0

# Bucle infinito hasta que acierte
while True:

    # Sumamos un intento cada vez que el usuario prueba
    intents = intents + 1

    # Pedimos un número al usuario
    numeroUsuari = int(input("Quin número he pensat? "))

    # Si acierta → terminamos el programa
    if numeroUsuari == numeroSecret:
        print("Has encertat en", intents, "intents")
        break

    # Si el número secreto es mayor
    elif numeroSecret > numeroUsuari:
        print("És més gran")

    # Si el número secreto es menor
    else:
        print("És més petit")