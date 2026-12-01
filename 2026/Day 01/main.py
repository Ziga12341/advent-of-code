import unittest
from os import times
from pathlib import Path
from collections import Counter
from math import prod

HERE: Path = Path(__file__).parent
SMALL_INPUT: Path = HERE / "small_input.txt"
INPUT: Path = HERE / "input.txt"


def read_lines(path: Path) -> list[str]:
    """One string per input line, without the trailing newline."""
    return path.read_text(encoding="utf-8").splitlines()


def part_1(lines: list[str]) -> int:
    # multiplay all top 3 ids which ares sorted by how many times they are in list and pick top 3 to multiplay tme with prod form math module
    return prod(int(id) for counter, id in sorted((counter, id) for id, counter in Counter(lines).items())[-3:])


print(part_1(read_lines(INPUT)))


def part_2(lines: list[str]) -> int | str:
    ...


class TestFunctions(unittest.TestCase):
    def setUp(self) -> None:
        self.small: list[str] = read_lines(SMALL_INPUT)
        self.large: list[str] = read_lines(INPUT)

    def test_part_1(self) -> None:
        self.assertEqual(part_1(self.small), 186276)
        self.assertEqual(part_1(self.large), 208811148)

    def test_part_2(self) -> None:
        self.assertEqual(part_2(self.small), None)


if __name__ == "__main__":
    puzzle_input: list[str] = read_lines(INPUT)
    print("First part: ", part_1(puzzle_input))
    print("Second part: ", part_2(puzzle_input))
