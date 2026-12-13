from collections import Counter
from pathlib import Path


def riordina_programma(waypoint: str, program: str) -> tuple[str, int]:
    """Sceglie a ogni passo il colore disponibile più lontano."""
    if not waypoint.startswith("r"):
        raise ValueError("Il waypoint deve iniziare con 'r'.")

    rimanenti = Counter(program)
    riordinato = []
    posizione = 0

    while rimanenti:
        destinazione = posizione
        for colore in rimanenti:
            prossima = waypoint.find(colore, posizione + 1)
            if prossima == -1:
                raise ValueError(
                    f"Il colore {colore!r} non compare dopo la posizione {posizione}."
                )
            if prossima > destinazione:
                destinazione = prossima

        scelto = waypoint[destinazione]
        riordinato.append(scelto)
        rimanenti[scelto] -= 1
        if rimanenti[scelto] == 0:
            del rimanenti[scelto]
        posizione = destinazione

    return "".join(riordinato), posizione


def main() -> None:
    percorso_input = Path(__file__).resolve().parents[1] / "input.txt"
    program = percorso_input.read_text(encoding="utf-8").strip()
    waypoint = "roygbv" * (len(program) + 1)
    _, distanza = riordina_programma(waypoint, program)
    print(distanza)


if __name__ == "__main__":
    main()
