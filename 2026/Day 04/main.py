import unittest
from pathlib import Path
from itertools import combinations, permutations, product, repeat

HERE: Path = Path(__file__).parent
SMALL_INPUT: Path = HERE / "small_input.txt"
INPUT: Path = HERE / "input.txt"


def read_lines(path: Path) -> list[str]:
    """One string per input line, without the trailing newline."""
    return path.read_text(encoding="utf-8").strip().splitlines()


print(read_lines(SMALL_INPUT))


def required_colours_positions(barcode: str):
    return [(i, color) for i, color in enumerate(barcode) if color is not "?"]


print(required_colours_positions('rgbrgbrgbr'))
print(required_colours_positions('?rv'))
print(required_colours_positions('o??v???y'))


def colors_in_barcode(barcode: str):
    return {color for color in barcode if color != "?"}


print(colors_in_barcode('rgbrgbrgbr'))


def is_valid_barcode(suggested_barcode: str, color_positions_in_barcode: list[tuple[int, str]]):
    # this is from large input (calculate later)
    longest_barcode_char = 10
    repeated_barcode: str = suggested_barcode * longest_barcode_char
    for color_position, color in color_positions_in_barcode:
        if repeated_barcode[color_position] != color:
            return False
    return True


print(is_valid_barcode("b", [(6, "b")]))
print(is_valid_barcode("ovyvo", required_colours_positions("o??v???y")))


def list_of_colors_permutations_in_barcode(set_of_colors_in_barcode: set[str], number_of_instructions: int = None) -> list[str]:
    return ["".join(barcode) for barcode in permutations(set_of_colors_in_barcode, number_of_instructions)]


def minimum_instructions_for_valid_barcode(barcode: str) -> int | bool:
    set_of_colors_in_barcode = colors_in_barcode(barcode)
    if set_of_colors_in_barcode == set():
        return 1
    for number_of_instructions in range(int(len(barcode))):
        # product always add one more color to barcode so each iteration we get + 1
        for next_color in ["".join(e) for e in product(set_of_colors_in_barcode, repeat=number_of_instructions)]:
            list_off_all_possible_colors = list(set_of_colors_in_barcode) + (list(next_color))
            current_set_of_combinations = ["".join(e) for e in permutations(list_off_all_possible_colors)]
            for combination in current_set_of_combinations:
                if is_valid_barcode(combination, required_colours_positions(barcode)):
                    return number_of_instructions + len(set_of_colors_in_barcode)

    return False


print(minimum_instructions_for_valid_barcode("??bg?v??"))

# this one should not be 0
print(minimum_instructions_for_valid_barcode("?yy?oo?"))


# # problematic
# print(minimum_instructions_for_valid_barcode("oo?goyvb"))
# # takes ages:
# print(minimum_instructions_for_valid_barcode("yr?????"))

def part_1(path: Path) -> int | str:
    return sum(minimum_instructions_for_valid_barcode(barcode) for barcode in read_lines(path))


print("Part 1: ", part_1(INPUT))
print("Part 1: ", part_1(SMALL_INPUT))


# input part 1 too low: 7701
# input part 1 with added problematic 8 try 7709 still too low


def part_2(lines: list[str]) -> int | str:
    ...


class TestFunctions(unittest.TestCase):
    def setUp(self) -> None:
        self.small: list[str] = read_lines(SMALL_INPUT)
        self.large: list[str] = read_lines(INPUT)

    def test_minimum_instructions_for_valid_barcode(self):
        self.assertEqual(minimum_instructions_for_valid_barcode("????"), 1)
        self.assertEqual(minimum_instructions_for_valid_barcode("??b?????"), 1)
        self.assertEqual(minimum_instructions_for_valid_barcode("?rv"), 2)
        self.assertEqual(minimum_instructions_for_valid_barcode("??bg?v??"), 4)
        self.assertEqual(minimum_instructions_for_valid_barcode("o??v???y"), 5)
        self.assertNotEqual(minimum_instructions_for_valid_barcode("?yy?oo?"), 0)

    def test_part_1(self) -> None:
        self.assertEqual(part_1(SMALL_INPUT), 16)
        self.assertEqual(part_1(INPUT), 8066)

    def test_part_2(self) -> None:
        self.assertEqual(part_2(self.small), None)


if __name__ == "__main__":
    print("First part: ", part_1(INPUT))
    print("Second part: ", part_2(INPUT))
