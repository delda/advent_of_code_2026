import re
from pathlib import Path


PULSANTE = re.compile(r"\[([*/]?[0-9]+|[0-9]+->[0-9]+|oct|bksp)\]")


def premi(valore: int, pulsante: str) -> int:
    if pulsante == "oct":
        return int(format(valore, "o"))
    if pulsante == "bksp":
        return valore // 10
    if pulsante.startswith("*"):
        return valore * int(pulsante[1:])
    if pulsante.startswith("/"):
        return valore // int(pulsante[1:])
    if "->" in pulsante:
        origine, destinazione = pulsante.split("->")
        return int(str(valore).replace(origine, destinazione))
    return int(str(valore) + pulsante)


def somma_raggiungibili(testo: str) -> int:
    """Somma i valori distinti raggiungibili in al massimo tre pressioni."""
    pulsanti = set()
    posizione = 0
    for corrispondenza in PULSANTE.finditer(testo):
        pulsante = corrispondenza[1]
        pulsanti.add(pulsante)
        posizione = corrispondenza.end()

    raggiunti = {0}
    nuovi = {0}
    for _ in range(3):
        nuovi = {
            premi(valore, pulsante)
            for valore in nuovi
            for pulsante in pulsanti
        } - raggiunti
        raggiunti.update(nuovi)

    return sum(raggiunti)


if __name__ == "__main__":
    percorso_input = Path(__file__).resolve().parents[1] / "input.txt"
    print(somma_raggiungibili(percorso_input.read_text(encoding="utf-8")))
