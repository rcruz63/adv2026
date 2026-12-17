from pathlib import Path


def contar_frecuencias(ruta_fichero: Path | str) -> dict[int, int]:
    """Lee los IDs del fichero y devuelve cuántas veces aparece cada uno."""
    frecuencias: dict[int, int] = {}
    with open(ruta_fichero, "r", encoding="utf-8") as fichero:
        for linea in fichero:
            texto = linea.strip()
            # Ignoramos líneas en blanco para tolerar saltos finales del fichero.
            if not texto:
                continue
            numero = int(texto)
            frecuencias[numero] = frecuencias.get(numero, 0) + 1
    return frecuencias


def ordenar_por_frecuencia(frecuencias: dict[int, int]) -> list[tuple[int, int]]:
    """Ordena los pares (id, frecuencia) de menor a mayor frecuencia."""
    # Ordenar una sola vez permite reutilizar la misma estructura en ambas partes.
    return sorted(frecuencias.items(), key=lambda par: par[1])


def resolver_parte_1(ruta_fichero: Path | str) -> int:
    """Devuelve el producto de los tres IDs más frecuentes del fichero."""
    ordenados = ordenar_por_frecuencia(contar_frecuencias(ruta_fichero))
    # Al estar ordenados de menor a mayor, los tres más frecuentes van al final.
    return ordenados[-1][0] * ordenados[-2][0] * ordenados[-3][0]


def resolver_parte_2(ruta_fichero: Path | str) -> int:
    """Devuelve el producto de los tres IDs menos frecuentes del fichero."""
    ordenados = ordenar_por_frecuencia(contar_frecuencias(ruta_fichero))
    # Al estar ordenados de menor a mayor, los tres menos frecuentes van al inicio.
    return ordenados[0][0] * ordenados[1][0] * ordenados[2][0]


if __name__ == "__main__":
    ruta_real = Path(__file__).resolve().parent / "data" / "data1_1.txt"
    print(f"Día 1 - Parte 1: {resolver_parte_1(ruta_real)}")
    print(f"Día 1 - Parte 2: {resolver_parte_2(ruta_real)}")
