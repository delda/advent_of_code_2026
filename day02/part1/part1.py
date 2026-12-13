import sys
from pathlib import Path

DAY02_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DAY02_DIR))

from solve import conta_avanzamenti


if __name__ == "__main__":
    program = (DAY02_DIR / "input.txt").read_text().strip()
    waypoint = "roygbv" * (len(program) + 1)
    print(conta_avanzamenti(waypoint, program))
