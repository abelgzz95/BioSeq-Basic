
# Solicitar una secuencia de ADN
adn = input("Introduce una secuencia de ADN: ").strip().upper()

# Validar la secuencia: no vacia y solo A, T, C, G
if not adn or any(base not in "ATCG" for base in adn):
    print("Error: secuencia de ADN no valida")
    raise SystemExit(1)

# Mostrar la secuencia introducida
print("Secuencia introducida:", adn)

# Calcular la longitud de la secuencia
longitud = len(adn)

# Mostrar la longitud
print("Longitud:", longitud)

# Calcular la composicion nucleotidica
a = adn.count("A")
t = adn.count("T")
c = adn.count("C")
g = adn.count("G")

# Mostrar la composicion nucleotidica
print("Composicion nucleotidica:")
print("Adenina:", a)
print("Timina:", t)
print("Citosina:", c)
print("Guanina:", g)
# Calcular los porcentajes GC y AT
gc = (g + c) / longitud * 100
at = (a + t) / longitud * 100

# Mostrar los porcentajes
print(f"Contenido GC: {gc:.2f} %")
print(f"Contenido AT: {at:.2f} %")

# Obtener el complemento inverso de la secuencia
tabla = str.maketrans("ATCG", "TAGC")
complementaria = adn.translate(tabla)
complemento_inverso = complementaria[::-1]

# Mostrar el complemento inverso
print("Complemento inverso:", complemento_inverso)

