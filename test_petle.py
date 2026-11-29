import unittest

from petle import odliczanie, silnia, suma_do


class TestPetle(unittest.TestCase):
    def test_suma_do(self):
        self.assertEqual(suma_do(1), 1)
        self.assertEqual(suma_do(5), 15)
        self.assertEqual(suma_do(100), 5050)

    def test_silnia(self):
        self.assertEqual(silnia(0), 1)
        self.assertEqual(silnia(1), 1)
        self.assertEqual(silnia(5), 120)

    def test_odliczanie(self):
        self.assertEqual(odliczanie(3), [3, 2, 1])
        self.assertEqual(odliczanie(1), [1])
        self.assertEqual(odliczanie(0), [])


if __name__ == "__main__":
    unittest.main()
