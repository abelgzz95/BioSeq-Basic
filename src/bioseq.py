
# Solicitar una secuencia de ADN
adn = input("Introduce una secuencia de ADN: ").strip().upper()

# Mostrar la secuencia introducida
print("Secuencia introducida:", adn)

# Calcular la longitud de la secuencia
longitud = len(adn)

# Mostrar la longitud
print("Longitud:", longitud)

# Calcular la composicion nucleotidica
conteo_a = adn.count("A")
conteo_t = adn.count("T")
conteo_c = adn.count("C")
conteo_g = adn.count("G")

# Mostrar la composicion nucleotidica
print("Composicion nucleotidica:")
print(" A:", conteo_a)
print(" T:", conteo_t)
print(" C:", conteo_c)
print(" G:", conteo_g)
