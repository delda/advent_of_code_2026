from part1 import sequenza_minima


def main() -> None:
    input_test = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""
    lunghezze_attese = (3, 2, 5, 4, 1, 1)
    totale = 0

    for testo, lunghezza_attesa in zip(input_test.splitlines(), lunghezze_attese):
        sequenza = sequenza_minima(testo)
        lunghezza = len(sequenza)
        assert lunghezza == lunghezza_attesa, (testo, sequenza, lunghezza_attesa)
        assert all(
            carattere == "?" or carattere == sequenza[indice % lunghezza]
            for indice, carattere in enumerate(testo)
        ), (testo, sequenza)
        totale += lunghezza

    assert totale == 16
    print(totale)


if __name__ == "__main__":
    main()
