from pathlib import Path

TEMPLATE: str = '''import unittest
from pathlib import Path

HERE: Path = Path(__file__).parent
SMALL_INPUT: Path = HERE / "small_input.txt"
INPUT: Path = HERE / "input.txt"


def read_lines(path: Path) -> list[str]:
    """One string per input line, without the trailing newline."""
    return path.read_text(encoding="utf-8").splitlines()


def part_1(lines: list[str]) -> int | str:
    ...


def part_2(lines: list[str]) -> int | str:
    ...


class TestFunctions(unittest.TestCase):
    def setUp(self) -> None:
        self.small: list[str] = read_lines(SMALL_INPUT)
        self.large: list[str] = read_lines(INPUT)

    def test_part_1(self) -> None:
        self.assertEqual(part_1(self.small), None)

    def test_part_2(self) -> None:
        self.assertEqual(part_2(self.small), None)


if __name__ == "__main__":
    puzzle_input: list[str] = read_lines(INPUT)
    print("First part: ", part_1(puzzle_input))
    print("Second part: ", part_2(puzzle_input))
'''

FILES: dict[str, str] = {"main.py": TEMPLATE, "input.txt": "", "small_input.txt": ""}

root: Path = Path.cwd()
# a `for` line cannot carry a type hint, so the loop variables are declared here
day: int
file_name: str
content: str
for day in range(1, 26):
    day_dir: Path = root / f"Day {day:02d}"
    day_dir.mkdir(exist_ok=True)
    for file_name, content in FILES.items():
        file_path: Path = day_dir / file_name
        if not file_path.exists():  # never overwrite existing work
            file_path.write_text(content, encoding="utf-8")
