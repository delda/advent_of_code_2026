import sys
from collections import deque
from pathlib import Path

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from day05.part1.part1 import PULSANTE, premi


def somma_raggiungibili(testo: str) -> int:
    """Somma i valori distinti raggiungibili su un display a quattro cifre."""
    pulsanti = set(PULSANTE.findall(testo))
    raggiunti = {0}
    da_esplorare = deque([0])

    while da_esplorare:
        valore = da_esplorare.popleft()
        for pulsante in pulsanti:
            risultato = premi(valore, pulsante)
            if risultato <= 9999 and risultato not in raggiunti:
                raggiunti.add(risultato)
                da_esplorare.append(risultato)

    return sum(raggiunti)


if __name__ == "__main__":
    percorso_input = Path(__file__).resolve().parents[1] / "input.txt"
    print(somma_raggiungibili(percorso_input.read_text(encoding="utf-8")))
