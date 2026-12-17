import unittest

from part1 import somma_raggiungibili


class TestSommaRaggiungibili(unittest.TestCase):
    def test_esempio_finale(self):
        pulsanti = "[9] [*9] [/2] [1->9] [oct] [bksp]"
        self.assertEqual(somma_raggiungibili(pulsanti), 4268)


if __name__ == "__main__":
    unittest.main()
