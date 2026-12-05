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

# we are going down only one way and takes second candidates optimally only possible once and not taking the once which are directly under first tree (diff only y) just not to count them twice
def part_2(file_path: Path) -> int | str:
    count_squares = 0
    # get where are all trees
    forest_map = read_forest_map(file_path)
    all_tree_positions = tree_positions(file_path)
    for line_index, forest_line in enumerate(forest_map):
        for first_index, first_position_element in enumerate(forest_line):
            if first_position_element == "#":
                # we get all trees in first line
                # now we look only for second tree and we look right + 1 and down from first tree in a set of all trees
                for second_tree_candidates in {(x, y) for x, y in all_tree_positions if x > first_index and y >= line_index}:
                    # here we get all candidates for second tree
                    # now we calculate diff from first to second
                    x2, y2 = second_tree_candidates
                    x_diff_first = x2 - first_index
                    y_diff_first = y2 - line_index
                    # here we need to calculate diff for third tree and forth tree and figure out if they are also in candidates
                    # for second x become y and y become -x
                    x_diff_second = -y_diff_first
                    y_diff_second = x_diff_first
                    # third become as first but all negative
                    x_diff_third = -x_diff_first
                    y_diff_third = -y_diff_first
                    # now we establish third and forth tree and check if they are in all trees
                    third_tree_candidate = x2 + x_diff_second, y2 + y_diff_second
                    x3, y3 = third_tree_candidate
                    fourth_tree_candidate = x3 + x_diff_third, y3 + y_diff_third
                    if third_tree_candidate in all_tree_positions and fourth_tree_candidate in all_tree_positions:
                        count_squares += 1
    return count_squares
                    
                    
                    
print("Second part: ",part_2(INPUT))

class TestFunctions(unittest.TestCase):
    def setUp(self) -> None:
        self.small: list[str] = read_forest_map(SMALL_INPUT)
        self.large: list[str] = read_forest_map(INPUT)

    def test_part_1(self) -> None:
        self.assertEqual(part_1(SMALL_INPUT), 5)
        self.assertEqual(part_1(INPUT), 290)

    def test_part_2(self) -> None:
        self.assertEqual(part_2(SMALL_INPUT), 6)
        self.assertEqual(part_2(INPUT), 1115)


if __name__ == "__main__":
    puzzle_input: list[str] = read_forest_map(INPUT)
    print("First part: ", part_1(INPUT))
    print("Second part: ", part_2(INPUT))
