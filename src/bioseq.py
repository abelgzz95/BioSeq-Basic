
# Solicitar una secuencia de ADN
adn = input("Introduce una secuencia de ADN: ").strip().upper()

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
