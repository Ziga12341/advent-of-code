from pathlib import Path

TEMPLATE: str = '''import unittest
from pathlib import Path

HERE: Path = Path(__file__).parent
SMALL_INPUT: Path = HERE / "small_input.txt"
INPUT: Path = HERE / "input.txt"


def read_lines(path: Path) -> list[str]:
    """One string per input line; empty lines at the start and end of the file are dropped."""
    return path.read_text(encoding="utf-8").strip("\\n").splitlines()


def part_1(path: Path) -> int | str:
    lines: list[str] = read_lines(path)
    ...


def part_2(path: Path) -> int | str:
    lines: list[str] = read_lines(path)
    ...


class TestFunctions(unittest.TestCase):
    def test_part_1(self) -> None:
        self.assertEqual(part_1(SMALL_INPUT), None)
        # self.assertEqual(part_1(INPUT), ...)  # add the real answer once the site accepts it

    def test_part_2(self) -> None:
        self.assertEqual(part_2(SMALL_INPUT), None)
        # self.assertEqual(part_2(INPUT), ...)


if __name__ == "__main__":
    print("First part: ", part_1(INPUT))
    print("Second part: ", part_2(INPUT))
'''

FILES: dict[str, str] = {"main.py": TEMPLATE, "input.txt": "", "small_input.txt": ""}

root: Path = Path.cwd()
# a `for` line cannot carry a type hint, so the loop variables are declared here
day: int
file_name: str
content: str
for day in range(1, 13):  # 12 puzzles a year since 2025; use 26 for the older 25-day years
    day_dir: Path = root / f"Day {day:02d}"
    day_dir.mkdir(exist_ok=True)
    for file_name, content in FILES.items():
        file_path: Path = day_dir / file_name
        if not file_path.exists():  # never overwrite existing work
            file_path.write_text(content, encoding="utf-8")
