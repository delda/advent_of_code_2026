import unittest

from part1 import conta_avanzamenti


class TestContaAvanzamenti(unittest.TestCase):
    def test_esempi(self):
        waypoint = "roygbv" * 8
        esempi = [("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)]

        for program, risultato_atteso in esempi:
            with self.subTest(program=program):
                self.assertEqual(conta_avanzamenti(waypoint, program), risultato_atteso)


if __name__ == "__main__":
    unittest.main()
