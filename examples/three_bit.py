"""Reproduce the two cubes of Figure 1 from just six observations."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from verify import decode, inspect


def bits_left_first(x):
    return f"{x:03b}"[::-1]


def main():
    # Each key specifies the fixed bit. All other coordinates are free.
    observations = {
        "0**": "011", "1**": "111",
        "*0*": "101", "*1*": "011",
        "**0": "100", "**1": "011",
    }
    data = {}
    for face, sink in observations.items():
        base = int(face.replace("*", "0")[::-1], 2)
        mask = sum(1 << i for i, bit in enumerate(face) if bit == "*")
        data[base, mask] = int(sink[::-1], 2)

    solutions = decode(3, data)
    print("Source    C at A=B=0    Combed")
    for root, orientation in sorted(solutions.items()):
        profile, bad = inspect(3, orientation)
        assert profile == data
        c = int(bool(orientation[0, 4] & 4))
        assert (c == 0) == (bad == 3) == (root == 4)
        print(f"{bits_left_first(root)}       {c}             {'yes' if not bad else 'no'}")
    assert len(solutions) == 4
    print("All four orientations agree on the six square sinks.")


if __name__ == "__main__":
    main()
