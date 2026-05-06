# Pedimos el DNI
dni = int(input("Dona'm el DNI: "))

# Lista de letras del NIF
lletres = "TRWAGMYFPDXBNJZSQVHLCKE"

# Calculamos el resto de dividir el DNI entre 23
rest = dni % 23

# Buscamos la letra correspondiente
lletra = lletres[rest]

# Mostramos el NIF completo
print("El NIF és", str(dni) + lletra)