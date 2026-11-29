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