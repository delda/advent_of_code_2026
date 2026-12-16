from pathlib import Path


def lunghezza_minima(testo: str) -> int:
    """Restituisce la lunghezza minima di una sequenza che completa il testo."""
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
            return lunghezza

    return 0


def main() -> None:
    percorso_input = Path(__file__).resolve().parents[1] / "input.txt"
    testo = "".join(percorso_input.read_text(encoding="utf-8").splitlines())
    print(lunghezza_minima(testo))


if __name__ == "__main__":
    main()
