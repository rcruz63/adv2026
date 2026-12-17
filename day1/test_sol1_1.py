from pathlib import Path
import unittest

from sol1_1 import resolver_parte_1

# Resultado oficial del ejemplo del enunciado: 76 * 57 * 43 = 186276.
RESULTADO_ESPERADO_EJEMPLO = 186276


class TestDia1Parte1(unittest.TestCase):
    """Pruebas para la primera parte del Día 1."""

    def test_ejemplo_enunciado(self) -> None:
        # Usamos una ruta relativa al propio archivo para poder lanzar el test
        # desde la raíz del repositorio o desde la carpeta day1 sin fallos.
        ruta_ejemplo = Path(__file__).resolve().parent / "test1_1.txt"

        resultado = resolver_parte_1(ruta_ejemplo)

        self.assertEqual(resultado, RESULTADO_ESPERADO_EJEMPLO)


if __name__ == "__main__":
    unittest.main()
