# Pedimos el DNI (lo guardamos como texto porque no necesitamos operar con él)
dni = input("Dona'm el DNI: ")

# Pedimos el precio del artículo (lo convertimos a número decimal)
preu = float(input("Introdueix el preu de l'article: "))

# Pedimos el porcentaje de descuento
descompte = float(input("Introdueix el percentatge de descompte: "))

# Pedimos el porcentaje de IVA
iva = float(input("Introdueix el percentatge d'IVA: "))


# Calculamos cuánto dinero es el descuento
quantitat_descompte = preu * descompte / 100

# Restamos el descuento al precio inicial
preu_amb_descompte = preu - quantitat_descompte

# Calculamos el IVA sobre el precio CON DESCUENTO (esto es lo importante)
quantitat_iva = preu_amb_descompte * iva / 100

# Sumamos el IVA al precio con descuento
preu_final = preu_amb_descompte + quantitat_iva


# Mostramos el DNI
print(dni)

# Mostramos el precio final
print(preu_final)