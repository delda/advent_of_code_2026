import argparse
from pathlib import Path


def conta_quadrati(mappa: str) -> int:
    """Conta i quadrati con lati paralleli alla griglia e un albero a ogni vertice."""
    righe = mappa.splitlines()
    totale = 0

    for riga, celle in enumerate(righe):
        for colonna, cella in enumerate(celle):
            if cella != "#":
                continue

            limite_destra = min(len(celle), colonna + len(righe) - riga)
            for destra in range(colonna + 1, limite_destra):
                if celle[destra] != "#":
                    continue

                lato = destra - colonna
                riga_inferiore = righe[riga + lato]
                if (
                    destra < len(riga_inferiore)
                    and riga_inferiore[destra] == "#"
                    and riga_inferiore[colonna] == "#"
                ):
                    totale += 1

    return totale


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Conta i quadrati nella mappa.")
    parser.add_argument("input", type=Path, help="Percorso del file della mappa.")
    argomenti = parser.parse_args()

    try:
        mappa = argomenti.input.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as errore:
        parser.error(str(errore))

    print(conta_quadrati(mappa))
