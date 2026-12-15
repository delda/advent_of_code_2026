import argparse
from itertools import combinations
from pathlib import Path


def conta_quadrati(mappa: str) -> int:
    """Conta i quadrati, anche ruotati, con un albero a ogni vertice."""
    alberi = [
        (riga, colonna)
        for riga, celle in enumerate(mappa.splitlines())
        for colonna, cella in enumerate(celle)
        if cella == "#"
    ]
    posizioni_alberi = set(alberi)
    totale = 0

    # L'ordine per riga esclude i lati che salgono. Percorrendo un quadrato
    # in senso orario, uno solo dei lati rimanenti va verso destra.
    for (riga, colonna), (altra_riga, altra_colonna) in combinations(alberi, 2):
        spostamento_colonna = altra_colonna - colonna
        if spostamento_colonna <= 0:
            continue

        spostamento_riga = altra_riga - riga
        # Ruota il vettore del lato di 90 gradi in senso orario.
        terzo = (altra_riga + spostamento_colonna, altra_colonna - spostamento_riga)
        quarto = (riga + spostamento_colonna, colonna - spostamento_riga)
        if terzo in posizioni_alberi and quarto in posizioni_alberi:
            totale += 1

    return totale


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Conta i quadrati nella mappa, anche ruotati.")
    parser.add_argument("input", type=Path, help="Percorso del file della mappa.")
    argomenti = parser.parse_args()

    try:
        mappa = argomenti.input.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as errore:
        parser.error(str(errore))

    print(conta_quadrati(mappa))
