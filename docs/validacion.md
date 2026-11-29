# Validacion de la secuencia de ADN

## Normalizacion

Antes de validar, la entrada se normaliza con `strip()`, que elimina los espacios al inicio y al final, y con `upper()`, que convierte las letras a mayusculas. Por eso una entrada como `  atgc  ` se acepta como `ATGC`.

## Cadenas vacias

Si despues de la normalizacion la cadena esta vacia, el programa la rechaza, muestra `Error: secuencia de ADN no valida` y termina con codigo de salida 1. No calcula longitud, conteos ni porcentajes. Esto evita la division entre cero en el calculo de GC y AT.

## Caracteres permitidos

Solo se aceptan las bases `A`, `T`, `C` y `G`. Se rechazan `N`, otras letras, numeros, simbolos y espacios internos (por ejemplo, `A T`). La validacion es estricta.

## Funcionamiento

El bloque esta justo despues de la solicitud de la secuencia y antes de cualquier calculo. La condicion `not adn or any(base not in "ATCG" for base in adn)` detecta una cadena vacia o con al menos un caracter no permitido. En ese caso, `raise SystemExit(1)` detiene el programa con codigo de error 1. Una ejecucion valida termina con codigo 0.