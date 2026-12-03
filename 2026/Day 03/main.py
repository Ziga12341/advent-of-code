import unittest
from pathlib import Path

HERE: Path = Path(__file__).parent
SMALL_INPUT: Path = HERE / "small_input.txt"
INPUT: Path = HERE / "input.txt"


def read_forest_map(file_path: Path) -> list[str]:
    """One string per input line, without the trailing newline."""
    return file_path.read_text(encoding="utf-8").strip().splitlines()


# print(read_forest_map(SMALL_INPUT))

def tree_positions(file_path: Path, tree_symbol:str = "#"):
    forest_map = read_forest_map(file_path)
    all_tree_position = set()
    for y, line in enumerate(forest_map):
        for x, symbol in enumerate(line):
            if symbol == tree_symbol:
                all_tree_position.add((x, y))
    return all_tree_position
        
        
def part_1(file_path: Path) -> int | str:
    count_squares = 0
    forest_map = read_forest_map(file_path)
    all_tree_positions = tree_positions(file_path)
    for line_index, forest_line in enumerate(forest_map):
        for first_index, first_position_element in enumerate(forest_line):
            for second_index, second_position_element in enumerate(forest_line):
                if first_index < second_index and first_position_element == "#" and second_position_element == "#":
                    square_side_length = abs(first_index-second_index)
                    # just figure out if on the same length down with y there is also 2 trees... if yes this counts
                    y2 = line_index + square_side_length  
                    if (first_index, y2) in all_tree_positions and (second_index, y2) in all_tree_positions:
                        count_squares += 1
    return count_squares

print("First part: ", part_1(INPUT))


def part_2(lines: list[str]) -> int | str:
    ...


class TestFunctions(unittest.TestCase):
    def setUp(self) -> None:
        self.small: list[str] = read_forest_map(SMALL_INPUT)
        self.large: list[str] = read_forest_map(INPUT)

    def test_part_1(self) -> None:
        self.assertEqual(part_1(SMALL_INPUT), 5)
        self.assertEqual(part_1(INPUT), 290)

    def test_part_2(self) -> None:
        self.assertEqual(part_2(self.small), None)


if __name__ == "__main__":
    puzzle_input: list[str] = read_forest_map(INPUT)
    print("First part: ", part_1(INPUT))
    print("Second part: ", part_2(INPUT))
