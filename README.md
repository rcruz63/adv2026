# Advent of Code 2026

Seguimiento y soluciones en Python (sencillo y sin florituras) para los retos de [Advent of Code 2026](https://adventofcode.com/2026).

## Estructura del repositorio

Cada día es un paquete Python autocontenido en `dayX/` con sus propias subcarpetas de documentación y datos:

```text
adv2026/
├── main.py          # Menú interactivo para ejecutar días, partes y ejemplos/datos
├── pyproject.toml   # Configuración del proyecto Python (>= 3.13)
├── DEVLOG.md        # Bitácora diaria del proyecto
└── dayX/
    ├── __init__.py
    ├── docs/        # Enunciados en inglés (enX_1.md, enX_2.md) y español (esX_1.md, esX_2.md)
    ├── data/        # Datos reales (dataX_1.txt) y ejemplos (testX_1.txt)
    ├── solX.py      # Solución de las partes 1 y 2 del día
    └── test_solX.py # Tests unitarios con los ejemplos oficiales
```

Reglas de estilo: archivos < 200 líneas, funciones de 15 a 25 líneas con una sola responsabilidad, sin bucles ni `if` anidados y comentarios en español explicando el *porqué*. Consulta [DEVLOG.md](DEVLOG.md) para ver la bitácora detallada.

## Cómo ejecutar

```bash
# Lanzar el menú interactivo (permite elegir día, parte y ejemplo/datos reales)
python3 main.py

# Ejecutar toda la batería de tests desde la raíz del proyecto
python3 -m unittest discover -v
```

## Informe de los días

| Día | Reto | Enlaces | Estrellas | Crónica breve |
| :---: | :--- | :--- | :---: | :--- |
| [Día 1](day1/) | El cobertizo polvoriento | [Parte 1](day1/docs/es1_1.md) · [Parte 2](day1/docs/es1_2.md) · [Código](day1/sol1.py) · [Tests](day1/test_sol1.py) | ★☆ | Un temporal deja a los aviones en tierra y nos endosan un tren navideño lleno de polvo y cajas sin inventario. ¡Primera estrella al saco cazando los tres ID más repetidos! Segunda parte ya implementada y en verde sobre el ejemplo para rescatar chismes, chirimbolos y tornillos. |
