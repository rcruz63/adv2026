# DEVLOG — Advent of Code 2026

Bitácora del repositorio para documentar decisiones, avances y aprendizajes día a día.

## Reglas acordadas

- Python sencillo, sin florituras y legible.
- Archivos de menos de 200 líneas y funciones de 15 a 25 líneas con una sola responsabilidad.
- Sin bucles anidados y sin `if` anidados.
- Comentarios en español explicando el *porqué*.
- Commits pequeños y frecuentes siguiendo *Conventional Commits*.
- Estructura por día (`dayX/`): `enX_1.md`, `esX_1.md`, `dataX_1.txt` (y `_2` para la segunda parte).

## 2026-12-17 — Arranque del proyecto y Día 1 (Parte 1)

- Se establece la estructura del repositorio y las reglas de estilo.
- Se añade la traducción al español de España de la primera parte del Día 1 en `day1/es1_1.md` (*El cobertizo polvoriento*).
- Se incorporan los datos de ejemplo (`day1/test1_1.txt`) y el test unitario (`day1/test_sol1_1.py`) con `unittest`, verificando que falla en rojo hasta crear `day1/sol1_1.py`.
- Pendiente: implementar `resolver_parte_1` en `day1/sol1_1.py` para pasar el test y obtener el resultado de la parte 1.
