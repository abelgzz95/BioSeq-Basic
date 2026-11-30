# Complemento inverso del ADN

## Fundamento científico

Las dos hebras de ADN son complementarias y antiparalelas. La adenina (A) se aparea con la timina (T), mientras que la citosina (C) se aparea con la guanina (G). Si una hebra se lee de 5' a 3', su pareja está orientada de 3' a 5'. Para escribir esta segunda hebra en la convención de 5' a 3', se sustituyen las bases por sus complementarias y se lee el resultado en orden inverso.

## Implementación en Python

El programa obtiene el complemento inverso después de validar la entrada y calcular la longitud, composición y porcentajes GC y AT. La tabla `str.maketrans("ATCG", "TAGC")` establece las cuatro sustituciones de bases. `adn.translate(tabla)` genera la cadena complementaria y `complementaria[::-1]` invierte su orden. Finalmente, `print()` muestra el resultado sin cambiar la secuencia original.

La validación existente conserva su comportamiento: se eliminan espacios externos, se convierten las letras a mayúsculas y se rechazan las entradas vacías o con caracteres ajenos a A, T, C y G antes de realizar cálculos.

## Ejemplo

```text
Original:             5' ATGC 3'
Complementaria:       3' TACG 5'
Complemento inverso:  5' GCAT 3'
```

## Referencias

- National Human Genome Research Institute (NHGRI). [Base Pair](https://www.genome.gov/genetics-glossary/Base-Pair).
- Python Software Foundation. [Tipos integrados: cadenas y operaciones de secuencia](https://docs.python.org/es/3/library/stdtypes.html).
