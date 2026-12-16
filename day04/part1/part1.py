from pathlib import Path


def sequenza_minima(testo: str) -> str:
    """Restituisce una sequenza minima che, ripetuta, completa il testo."""
    caratteri_fissi = [
        (indice, carattere)
        for indice, carattere in enumerate(testo)
        if carattere != "?"
    ]

    for lunghezza in range(1, len(testo) + 1):
        vincoli: dict[int, str] = {}
        for indice, carattere in caratteri_fissi:
            posizione = indice % lunghezza
            if vincoli.setdefault(posizione, carattere) != carattere:
                break
        else:
            return "".join(vincoli.get(posizione, "r") for posizione in range(lunghezza))

    return ""


def main() -> None:
    percorso_input = Path(__file__).resolve().parents[1] / "input.txt"
    with percorso_input.open(encoding="utf-8") as righe:
        totale = sum(len(sequenza_minima(riga.rstrip("\n"))) for riga in righe)
    print(totale)


if __name__ == "__main__":
    main()
