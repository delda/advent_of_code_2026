from collections import Counter
from math import prod
from pathlib import Path


def main():
    input_path = Path(__file__).with_name("input.txt")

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

    top_three = counts.most_common(3)

    print(f"{prod(number for number, _ in top_three)}")


if __name__ == "__main__":
    main()
