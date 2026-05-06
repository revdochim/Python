import random  # Librería para números aleatorios

# Generamos número entre 1 y 10
numeroSecret = random.randint(1, 10)

# Número máximo de intentos
maxIntents = 3

# Contador de intentos
intents = 0

# Variable para saber si ha ganado
haGuanyat = False

# Bucle mientras queden intentos
while intents < maxIntents:

    # Sumamos intento
    intents = intents + 1

    # Pedimos número
    numeroUsuari = int(input("Quin número he pensat? "))

    # Si acierta
    if numeroUsuari == numeroSecret:
        print("Has guanyat!")
        haGuanyat = True
        break

    # Si no acierta, damos pista
    elif numeroSecret > numeroUsuari:
        print("És més gran")
    else:
        print("És més petit")


# Si no ha ganado después de los intentos
if haGuanyat == False:
    print("Has perdut. El número era", numeroSecret)