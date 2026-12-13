import unittest

from part2 import riordina_programma


class TestRiordinaProgramma(unittest.TestCase):
    def test_esempi(self):
        waypoint = "roygbv" * 19
        esempi = [
            ("rybryb", 32),
            ("groovyyoyo", 55),
            ("roygbvroygbvroygbv", 103),
        ]

        for program, distanza_attesa in esempi:
            with self.subTest(program=program):
                _, distanza = riordina_programma(waypoint, program)
                self.assertEqual(distanza, distanza_attesa)

    def test_waypoint_non_periodico(self):
        self.assertEqual(riordina_programma("rybry", "yb"), ("by", 4))


if __name__ == "__main__":
    unittest.main()
