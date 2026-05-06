# Bucle infinito para que el programa se repita
while True:

    # Pedimos el primer número (puede tener decimales)
    primerNumero = float(input("Introdueix el primer número: "))

    # Pedimos el segundo número
    segonNumero = float(input("Introdueix el segon número: "))

    # Pedimos la operación
    operacio = input("Quina operació vols fer (+ - * / %): ")



    # Suma
    if operacio == "+":
        resultat = primerNumero + segonNumero
        print("Resultat:", resultat)

    # Resta
    elif operacio == "-":
        resultat = primerNumero - segonNumero
        print("Resultat:", resultat)

    # Multiplicación
    elif operacio == "*":
        resultat = primerNumero * segonNumero
        print("Resultat:", resultat)

    # División
    elif operacio == "/":
        resultat = primerNumero / segonNumero
        print("Resultat:", resultat)

    # Módulo (resto de la división)
    elif operacio == "%":
        resultat = primerNumero % segonNumero
        print("Resultat:", resultat)

    # Si la operación NO es válida → termina el programa
    else:
        print("Operació no reconeguda. Finalitzant programa...")
        break