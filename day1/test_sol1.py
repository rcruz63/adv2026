from pathlib import Path
import unittest

from day1.sol1 import resolver_parte_1, resolver_parte_2

# Resultados oficiales del ejemplo del enunciado:
# Parte 1: 76 * 57 * 43 = 186276; Parte 2: 45 * 78 * 55 = 193050.
RESULTADO_ESPERADO_PARTE_1 = 186276
RESULTADO_ESPERADO_PARTE_2 = 193050

# Ruta construida desde __file__ para que el test funcione desde cualquier carpeta.
RUTA_EJEMPLO = Path(__file__).resolve().parent / "data" / "test1_1.txt"


class TestDia1(unittest.TestCase):
    """Pruebas unitarias para las dos partes del Día 1."""

    def test_parte_1_ejemplo(self) -> None:
        """Verifica que la parte 1 devuelve el resultado del ejemplo oficial."""
        self.assertEqual(resolver_parte_1(RUTA_EJEMPLO), RESULTADO_ESPERADO_PARTE_1)

    def test_parte_2_ejemplo(self) -> None:
        """Verifica que la parte 2 devuelve el resultado del ejemplo oficial."""
        self.assertEqual(resolver_parte_2(RUTA_EJEMPLO), RESULTADO_ESPERADO_PARTE_2)


if __name__ == "__main__":
    unittest.main()
