# Creamos listas para guardar nombres y precios
nomsProductes = []
preusProductes = []

# --- INTRODUCCIÓN DE PRODUCTOS ---

while True:

    # Pedimos el nombre del producto
    nom = input("Introdueix el nom del producte (o $ per acabar): ")

    # Si escribe $ → terminamos de introducir productos
    if nom == "$":
        break

    # Pedimos el precio
    preu = float(input("Introdueix el preu: "))

    # Si el precio es 0 o negativo → terminamos
    if preu <= 0:
        break

    # Guardamos los datos en las listas
    nomsProductes.append(nom)
    preusProductes.append(preu)


# --- MOSTRAR CATÁLOGO ---

print("\nLLIBRERIA ESCOLAR")
print("-------------------------")

# Recorremos todos los productos
for i in range(len(nomsProductes)):

    # Mostramos número, nombre y precio
    print(i + 1, "-", nomsProductes[i], ".........", preusProductes[i], "€")

print("-------------------------")
print("0 - PAGAR")


# --- COMPRA ---

total = 0  # variable para acumular el total

while True:

    # Preguntamos qué quiere comprar
    opcio = int(input("Quin article vols comprar? "))

    # Si elige 0 → termina
    if opcio == 0:
        break

    # Sumamos el precio del producto seleccionado
    # (opcio - 1 porque las listas empiezan en 0)
    total = total + preusProductes[opcio - 1]


# --- RESULTADO FINAL ---

print("Import total:", total, "€")