import unittest

from part2 import conta_quadrati


class TestContaQuadrati(unittest.TestCase):
    def test_esempi(self):
        esempi = [
            (
                "#..#..#\n"
                ".......\n"
                ".......\n"
                "#..#..#\n"
                ".......\n"
                ".......\n"
                "#..#..#",
                6,
            ),
            (
                "..#....\n"
                "....#..\n"
                ".#....#\n"
                "...#...\n"
                "#....#.\n"
                "..#....\n"
                "....#..",
                6,
            ),
            (
                "#.###\n"
                ".##.#\n"
                "##.##\n"
                ".#.#.\n"
                ".##.#",
                5,
            ),
            ("\n".join(["#######"] * 7), 196),
        ]

        for numero, (mappa, atteso) in enumerate(esempi, start=1):
            with self.subTest(esempio=numero):
                self.assertEqual(conta_quadrati(mappa), atteso)

    def test_quadrati_ruotati(self):
        esempi = [
            ".#...\n....#\n.....\n#....\n...#.",
            "..#..\n.....\n#...#\n.....\n..#..",
            "....#..\n.......\n#......\n.......\n......#\n.......\n..#....",
        ]

        for numero, mappa in enumerate(esempi, start=1):
            with self.subTest(esempio=numero):
                self.assertEqual(conta_quadrati(mappa), 1)


if __name__ == "__main__":
    unittest.main()
