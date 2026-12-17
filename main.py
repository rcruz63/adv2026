from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from day1.sol1 import resolver_parte_1 as day1_parte_1
from day1.sol1 import resolver_parte_2 as day1_parte_2

RAIZ_PROYECTO = Path(__file__).resolve().parent


@dataclass(frozen=True)
class ConfigDia:
    """Agrupa las funciones y ficheros de datos de un día del calendario."""

    numero: int
    titulo: str
    carpeta_datos: Path
    parte_1: Callable[[Path], int]
    parte_2: Callable[[Path], int]
    datos_1: str
    datos_2: str
    ejemplo_1: str
    ejemplo_2: str


# Registro central de días: añadir un nuevo día solo requiere crear una entrada aquí.
DIAS_DISPONIBLES: dict[int, ConfigDia] = {
    1: ConfigDia(
        numero=1,
        titulo="El cobertizo polvoriento",
        carpeta_datos=RAIZ_PROYECTO / "day1" / "data",
        parte_1=day1_parte_1,
        parte_2=day1_parte_2,
        datos_1="data1_1.txt",
        datos_2="data1_1.txt",
        ejemplo_1="test1_1.txt",
        ejemplo_2="test1_1.txt",
    ),
}

MAPA_PARTES: dict[str, list[int]] = {"1": [1], "2": [2], "3": [1, 2]}
MAPA_FUENTES: dict[str, str] = {"1": "ejemplo", "2": "datos"}


def pedir_opcion(mensaje: str, opciones_validas: set[str]) -> str:
    """Solicita una entrada por teclado hasta recibir una opción permitida."""
    while True:
        eleccion = input(mensaje).strip()
        if eleccion in opciones_validas:
            return eleccion
        print("Opción no válida. Inténtalo de nuevo.")


def seleccionar_dia() -> ConfigDia | None:
    """Muestra los días registrados y devuelve la configuración elegida o None al salir."""
    print("\n--- Advent of Code 2026 ---")
    for numero, config in sorted(DIAS_DISPONIBLES.items()):
        print(f"  {numero}. Día {numero}: {config.titulo}")
    print("  0. Salir")

    opciones = {"0"} | {str(numero) for numero in DIAS_DISPONIBLES}
    eleccion = pedir_opcion("Elige un día: ", opciones)
    if eleccion == "0":
        return None
    return DIAS_DISPONIBLES[int(eleccion)]


def seleccionar_partes() -> list[int]:
    """Pregunta qué parte del reto se quiere ejecutar."""
    print("\n¿Qué parte quieres ejecutar?")
    print("  1. Parte 1")
    print("  2. Parte 2")
    print("  3. Ambas partes")
    eleccion = pedir_opcion("Parte (1/2/3): ", set(MAPA_PARTES))
    return MAPA_PARTES[eleccion]


def seleccionar_fuente() -> str:
    """Pregunta si ejecutar sobre datos de ejemplo o sobre los datos reales."""
    print("\n¿Con qué fichero de datos?")
    print("  1. Ejemplo (test)")
    print("  2. Datos reales (data)")
    eleccion = pedir_opcion("Fuente (1/2): ", set(MAPA_FUENTES))
    return MAPA_FUENTES[eleccion]


def obtener_ejecucion(
    dia: ConfigDia, parte: int, fuente: str
) -> tuple[Callable[[Path], int], Path]:
    """Resuelve la función y la ruta del fichero para la combinación pedida."""
    # Un diccionario de despacho evita cadenas de condicionales anidados.
    despacho: dict[tuple[int, str], tuple[Callable[[Path], int], str]] = {
        (1, "ejemplo"): (dia.parte_1, dia.ejemplo_1),
        (1, "datos"): (dia.parte_1, dia.datos_1),
        (2, "ejemplo"): (dia.parte_2, dia.ejemplo_2),
        (2, "datos"): (dia.parte_2, dia.datos_2),
    }
    funcion, nombre_fichero = despacho[(parte, fuente)]
    return funcion, dia.carpeta_datos / nombre_fichero


def ejecutar_parte(dia: ConfigDia, parte: int, fuente: str) -> None:
    """Ejecuta una parte concreta e imprime su resultado por pantalla."""
    funcion, ruta = obtener_ejecucion(dia, parte, fuente)
    if not ruta.exists():
        print(f"No se encontró el fichero: {ruta}")
        return
    resultado = funcion(ruta)
    print(f"Día {dia.numero} | Parte {parte} ({fuente}: {ruta.name}) -> {resultado}")


def ejecutar_dia(dia: ConfigDia) -> None:
    """Recoge las preferencias del usuario y lanza las partes seleccionadas."""
    partes = seleccionar_partes()
    fuente = seleccionar_fuente()
    print()
    for parte in partes:
        ejecutar_parte(dia, parte, fuente)


def main() -> None:
    """Punto de entrada del menú interactivo del repositorio."""
    while True:
        dia = seleccionar_dia()
        if dia is None:
            print("¡Hasta la próxima estrella!")
            break
        ejecutar_dia(dia)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n¡Hasta la próxima estrella!")
