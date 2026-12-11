from collections import Counter
from math import prod
from pathlib import Path


def main():
    input_path = Path(__file__).parent.parent / "input.txt"

    counts = Counter()
    try:
        with input_path.open(encoding="utf-8-sig") as source:
            for line_number, line in enumerate(source, start=1):
                if not line.strip():
                    continue
                number = int(line)
                counts[number] += 1
    except (OSError, UnicodeError) as error:
        raise SystemExit(str(error)) from None

    least_frequent = sorted(counts, key=counts.__getitem__)[:3]

    print(prod(least_frequent))


if __name__ == "__main__":
    main()
