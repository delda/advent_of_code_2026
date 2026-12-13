def conta_avanzamenti(waypoint: str, program: str) -> int:
    """Conta gli spostamenti partendo dal primo carattere di waypoint."""
    posizione = 0
    for carattere in program:
        # La ricerca parte dalla posizione successiva, anche al primo passo.
        successiva = waypoint.find(carattere, posizione + 1)
        if successiva == -1:
            raise ValueError(
                f"Il carattere {carattere!r} non compare dopo la posizione {posizione}."
            )
        posizione = successiva
    return posizione


if __name__ == "__main__":
    try:
        waypoint = input().strip()
        program = input().strip()
        print(conta_avanzamenti(waypoint, program))
    except EOFError:
        raise SystemExit("Inserisci waypoint e program su due righe separate.") from None
    except ValueError as errore:
        raise SystemExit(str(errore)) from None
