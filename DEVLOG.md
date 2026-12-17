# DEVLOG — Advent of Code 2026

Bitácora del repositorio para documentar decisiones, avances y aprendizajes día a día.

## Reglas acordadas

- Python sencillo, sin florituras y legible.
- Archivos de menos de 200 líneas y funciones de 15 a 25 líneas con una sola responsabilidad.
- Sin bucles anidados y sin `if` anidados.
- Comentarios en español explicando el *porqué*.
- Commits pequeños y frecuentes siguiendo *Conventional Commits*.
- Estructura por día (`dayX/`): `docs/` (`enX_*.md`, `esX_*.md`), `data/` (`dataX_*.txt`, `testX_*.txt`), `solX.py` y `test_solX.py`.

## 2026-12-17 — Arranque del proyecto, Día 1 y normalización

- Se establece la estructura del repositorio y las reglas de estilo.
- Se añade la traducción al español de España de la primera parte del Día 1 (*El cobertizo polvoriento*).
- Se incorporan los datos de ejemplo y el test unitario con `unittest` (TDD).
- ¡Primera estrella conseguida! Superada la parte 1 del Día 1 y desbloqueada la parte 2.
- Se añade la traducción de la parte 2 (*chismes, chirimbolos y tornillos*).
- **Normalización del proyecto:**
  - Se separan los enunciados (`day1/docs/`) y los ficheros de datos (`day1/data/`) dentro de cada día.
  - Se elimina el `__init__.py` de la raíz y se cambian los imports de test a paquete (`from day1.sol1 import ...`) para que el linter y `unittest discover` funcionen sin errores.
  - Se normaliza `day1/sol1.py` (tipos, docstrings PEP 257, funciones pequeñas sin sombras de `input`) y se unifican los tests de ambas partes en `day1/test_sol1.py`.
  - Se implementa el menú interactivo en `main.py` para ejecutar cualquier día, parte (1, 2 o ambas) y fuente de datos (ejemplo o reales).
  - Se actualiza `README.md` con enlaces directos a cada día, enunciados, código y tests.
