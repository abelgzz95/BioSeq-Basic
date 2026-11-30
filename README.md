# Actividad 1: GitHub: crear un repositorio GitHub. Control de versiones.
## Url de repositorio:
https://github.com/abelgzz95/BioSeq-Basic

## Equipo B 1010
### Integrantes y contribuciones

| Integrante | Usuario de GitHub | Aportación |
| --- | --- | --- |
| Abel González Sánchez | [abelgzz95](https://github.com/abelgzz95) | Configuración del repositorio, licencia, estructura, documentación inicial y entrada de secuencias. |
| José Salvador Hernández Morales | [ironmchava](https://github.com/ironmchava) | Cálculo de longitud, datos de ejemplo, documentación, validación y registro de pruebas. |
| Pablo Augurio Hernández Romano | [cricket790601-glitch](https://github.com/cricket790601-glitch) | Composición nucleotídica y documentación. |
| Jennifer Alejandra Lara Ortega | [jennydlara1303](https://github.com/jennydlara1303) | Cálculo de porcentajes GC y AT y documentación de fórmulas. |
| Fernando López Espinoza | [KarmaM0nk3y](https://github.com/KarmaM0nk3y) | Complemento inverso, documentación científica y pruebas adicionales. |

---
# Proyecto: BioSeq Basic

## Descripción y justificación

BioSeq Basic es una herramienta de línea de comandos que permite analizar las características básicas de una secuencia de ADN y obtener su complemento inverso. El proyecto se eligió por su relación con la bioinformática y porque permite aplicar conceptos elementales de Python a un problema biológico, sin depender de bibliotecas externas.

Su desarrollo colaborativo permite practicar la organización de archivos, el control de versiones con Git y la publicación de aportaciones individuales en un repositorio compartido mediante GitHub.

## Objetivos

### Objetivo general

Desarrollar colaborativamente un programa en Python para el análisis básico de secuencias de ADN, aplicando los fundamentos de programación y control de versiones.

### Objetivos específicos

- Solicitar y normalizar una secuencia de ADN introducida por el usuario.
- Validar que la secuencia no esté vacía y contenga únicamente A, T, C y G.
- Determinar su longitud y contabilizar cada tipo de nucleótido.
- Calcular los porcentajes de contenido GC y AT.
- Obtener el complemento inverso de una secuencia de ADN en orientación 5′ → 3′.
- Comprobar los resultados con secuencias sintéticas y documentar el funcionamiento.
- Registrar las aportaciones individuales mediante confirmaciones de cambios (commits) descriptivas en Git.

## Funcionalidades y fundamento

| Funcionalidad | Descripción |
| --- | --- |
| Entrada y normalización | Solicita texto, elimina espacios externos y convierte las letras a mayúsculas. |
| Validación | Rechaza cadenas vacías y caracteres distintos de A, T, C y G. |
| Longitud | Determina el número de nucleótidos mediante `len()`. |
| Composición nucleotídica | Cuenta las apariciones de A, T, C y G mediante `count()`. |
| Contenido GC y AT | Calcula los porcentajes y presenta los resultados con dos decimales. |
| Complemento inverso | Sustituye cada base por su complementaria e invierte el orden de la secuencia. |

El contenido GC representa la proporción de guanina y citosina de la secuencia; el contenido AT representa la proporción de adenina y timina.

- GC (%) = (G + C) / longitud × 100.
- AT (%) = (A + T) / longitud × 100.

En las entradas válidas, ambos porcentajes suman 100 % antes del redondeo.

### Complemento inverso del ADN

Las dos hebras del ADN son antiparalelas. La adenina (A) se aparea con la timina (T), y la citosina (C) con la guanina (G). Para obtener el complemento inverso de una secuencia escrita de 5′ a 3′, primero se sustituyen las bases por sus complementarias y después se invierte su orden, de modo que la nueva secuencia también se exprese de 5′ a 3′.

```text
Original:             5′-ATGC-3′
Complementaria:       3′-TACG-5′
Complemento inverso:  5′-GCAT-3′
```

La operación tiene aplicaciones en el análisis y alineamiento de secuencias y en el diseño de cebadores para PCR (reacción en cadena de la polimerasa). Se propone utilizar `str.maketrans()` para definir las sustituciones, `translate()` para aplicarlas y `[::-1]` para invertir la secuencia.

## Requisitos

- Python 3 para ejecutar el programa.
- Git para clonar el repositorio y consultar su historial.
- Git Bash en Windows o una terminal compatible con Bash.

No se requiere instalar bibliotecas externas de Python.

## Instrucciones de uso

1. Clonar el repositorio:

   ```bash
   git clone https://github.com/abelgzz95/BioSeq-Basic.git
   ```

2. Acceder a la carpeta del proyecto:

   ```bash
   cd BioSeq-Basic
   ```

3. Ejecutar el programa:

   ```bash
   python src/bioseq.py
   ```

   Si la instalación utiliza `python3` en lugar de `python`, usar `python3 src/bioseq.py`.

4. Introducir una secuencia de ADN y presionar Enter.

### Ejemplo de ejecución esperado

```text
Introduce una secuencia de ADN: agg
Secuencia introducida: AGG
Longitud: 3
Composicion nucleotidica:
Adenina: 1
Timina: 0
Citosina: 0
Guanina: 2
Contenido GC: 66.67 %
Contenido AT: 33.33 %
Complemento inverso: CCT
```

Si se introduce `AXG` o una cadena vacía, el programa muestra `Error: secuencia de ADN no valida` y termina sin realizar los cálculos.

## Estructura del repositorio

```text
BioSeq-Basic/
├── data/
│   ├── .gitkeep
│   └── secuencias.txt
├── docs/
│   ├── .gitkeep
│   ├── longitud.md
│   ├── composicion_adn.md
│   ├── contenido_gc_at.md
│   ├── validacion.md
│   └── complemento_inverso.md
├── results/
│   ├── .gitkeep
│   └── resultados.md
├── src/
│   └── bioseq.py
├── LICENSE
└── README.md
```

| Recurso | Descripción |
| --- | --- |
| [`src/bioseq.py`](src/bioseq.py) | Código fuente del programa. |
| [`data/secuencias.txt`](data/secuencias.txt) | Secuencias sintéticas para pruebas manuales. |
| [`docs/longitud.md`](docs/longitud.md) | Longitud de secuencias. |
| [`docs/composicion_adn.md`](docs/composicion_adn.md) | Composición nucleotídica. |
| [`docs/contenido_gc_at.md`](docs/contenido_gc_at.md) | Fórmulas de contenido GC y AT. |
| [`docs/validacion.md`](docs/validacion.md) | Normalización y validación de entradas. |
| [`docs/complemento_inverso.md`](docs/complemento_inverso.md) | Fundamento y procedimiento del complemento inverso. |
| [`results/resultados.md`](results/resultados.md) | Resultados esperados y observados de las pruebas. |
| [`LICENSE`](LICENSE) | Licencia MIT. |


## Desarrollo colaborativo y control de versiones

Tras la configuración inicial, el equipo desarrolló el programa mediante aportaciones consecutivas en la rama principal (`main`). Cada integrante registró sus cambios con su propia identidad de Git.

Se utilizaron comandos como `git clone`, `git status`, `git fetch`, `git pull`, `git diff`, `git add`, `git commit`, `git push` y `git log` para obtener, revisar, registrar y compartir las modificaciones.

El historial completo permite verificar el desarrollo progresivo del programa y el trabajo colaborativo del equipo.

[Consultar historial completo de commits del proyecto](https://github.com/abelgzz95/BioSeq-Basic/commits/main/)

### Contribuciones individuales

| Etapa | Responsable | Aportación | Historial de contribuciones |
| --- | --- | --- | --- |
| v0.1 | Abel González Sánchez | Configuración inicial, organización y entrada de secuencias. | [Ver commits](https://github.com/abelgzz95/BioSeq-Basic/commits/main/?author=abelgzz95) |
| v0.2 | José Salvador Hernández Morales | Cálculo de longitud y secuencias de ejemplo. | [Ver commits](https://github.com/abelgzz95/BioSeq-Basic/commits/main/?author=ironmchava) |
| v0.3 | Pablo Augurio Hernández Romano | Composición nucleotídica. | [Ver commits](https://github.com/abelgzz95/BioSeq-Basic/commits/main/?author=cricket790601-glitch) |
| v0.4 | Jennifer Alejandra Lara Ortega | Cálculo de porcentajes GC y AT. | [Ver commits](https://github.com/abelgzz95/BioSeq-Basic/commits/main/?author=jennydlara1303) |
| v0.5 | José Salvador Hernández Morales | Validación de entradas y pruebas de funcionamiento. | [Ver commits](https://github.com/abelgzz95/BioSeq-Basic/commits/main/?author=ironmchava) |
| v1.0 | Fernando López Espinoza | Complemento inverso, documentación y pruebas adicionales. | [Ver commits](https://github.com/abelgzz95/BioSeq-Basic/commits/main/?author=KarmaM0nk3y) |

Los enlaces al historial de contribuciones permiten consultar directamente la autoría, fecha, descripción, archivos modificados y diferencias entre versiones de cada integrante.

## Alcance y limitaciones

El programa analiza una secuencia por ejecución. Solo admite las cuatro bases canónicas A, T, C y G; no admite códigos ambiguos como N, archivos FASTA ni secuencias con espacios internos. Los datos empleados son sintéticos y de uso exclusivamente académico y didáctico.

## Referencias de consulta

- [Documentación de Python 3](https://docs.python.org/es/3/).
- [Libro Pro Git](https://git-scm.com/book/es/v2).
- [Documentación de GitHub](https://docs.github.com/es).
