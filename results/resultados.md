# Resultados de las pruebas

Pruebas ejecutadas con `python src/bioseq.py` sobre la version con validacion, el 28 de noviembre de 2026. Se registra lo observado en la terminal, incluido el codigo de salida (`echo $?`).

| Entrada | Esperado | Observado | Coincide |
|---|---|---|---|
| `ATGCCGTA` | Longitud 8; A=T=C=G=2; GC y AT 50.00 %; codigo 0 | Longitud 8; A=T=C=G=2; GC 50.00 %; AT 50.00 %; codigo 0 | Si |
| `GGCC` | Longitud 4; GC 100.00 %; AT 0.00 %; codigo 0 | Longitud 4; A=0, T=0, C=2, G=2; GC 100.00 %; AT 0.00 %; codigo 0 | Si |
| `AATT` | Longitud 4; GC 0.00 %; AT 100.00 %; codigo 0 | Longitud 4; A=2, T=2, C=0, G=0; GC 0.00 %; AT 100.00 %; codigo 0 | Si |
| `AGG` | Longitud 3; GC 66.67 %; AT 33.33 %; codigo 0 | Longitud 3; A=1, T=0, C=0, G=2; GC 66.67 %; AT 33.33 %; codigo 0 | Si |
| dos espacios, `atgc`, dos espacios | Secuencia ATGC; longitud 4; GC y AT 50.00 %; codigo 0 | Secuencia introducida ATGC; longitud 4; A=T=C=G=1; GC 50.00 %; AT 50.00 %; codigo 0 | Si |
| `atgn` | Error: secuencia de ADN no valida; codigo 1 | Error: secuencia de ADN no valida; sin calculos; codigo 1 | Si |
| `A T` | Error: secuencia de ADN no valida; codigo 1 | Error: secuencia de ADN no valida; sin calculos; codigo 1 | Si |
| Vacio (solo Enter) | Error: secuencia de ADN no valida; sin calculos; codigo 1 | Error: secuencia de ADN no valida; sin calculos; codigo 1 | Si |

## Notas

- En el caso `atgn` se escribio en minusculas; `upper()` la convierte a `ATGN` antes de validar, por lo que el resultado es equivalente al caso `ATGN`.
- Antes de agregar la validacion, la entrada vacia produjo `ZeroDivisionError: division by zero` en la linea `gc = (g + c) / longitud * 100`. Con la validacion, el programa se detiene antes de cualquier calculo.

## Pruebas del complemento inverso

Aportación asignada a Fernando López Espinoza.

Fecha de ejecución: 29 de noviembre de 2026. Se ejecutó `python3 src/bioseq.py` en un proceso independiente por cada entrada (Python 3.14.6), mediante una comprobación automatizada que capturó la salida completa y el código de salida.

| Entrada | Esperado | Observado | Coincide |
|---|---|---|---|
| `ATGC` | Longitud 4; GC y AT 50.00 %; GCAT; código 0 | Longitud 4; A=T=C=G=1; GC 50.00 %; AT 50.00 %; GCAT; código 0 | Sí |
| `AGG` | Longitud 3; GC 66.67 %; AT 33.33 %; CCT; código 0 | Longitud 3; A=1, T=0, C=0, G=2; GC 66.67 %; AT 33.33 %; CCT; código 0 | Sí |
| `ATGCCGTA` | Longitud 8; GC y AT 50.00 %; TACGGCAT; código 0 | Longitud 8; A=T=C=G=2; GC 50.00 %; AT 50.00 %; TACGGCAT; código 0 | Sí |
| `GGCC` | Longitud 4; GC 100.00 %; AT 0.00 %; GGCC; código 0 | Longitud 4; A=0, T=0, C=2, G=2; GC 100.00 %; AT 0.00 %; GGCC; código 0 | Sí |
| `A` | Longitud 1; GC 0.00 %; AT 100.00 %; T; código 0 | Longitud 1; A=1, T=0, C=0, G=0; GC 0.00 %; AT 100.00 %; T; código 0 | Sí |
| `atgc` con dos espacios a cada lado | Secuencia ATGC; longitud 4; GC y AT 50.00 %; GCAT; código 0 | Secuencia ATGC; longitud 4; A=T=C=G=1; GC 50.00 %; AT 50.00 %; GCAT; código 0 | Sí |
| `AXG` | Error; sin cálculos; código 1 | Error: secuencia de ADN no valida; sin cálculos ni complemento inverso; código 1 | Sí |
| Vacía (solo Enter) | Error; sin cálculos; código 1 | Error: secuencia de ADN no valida; sin cálculos ni complemento inverso; código 1 | Sí |

Resultado: 8 de 8 pruebas coinciden. En las seis entradas válidas, la suma de las bases coincide con la longitud y el complemento inverso aparece al final. Las dos entradas inválidas terminan sin cálculos.
