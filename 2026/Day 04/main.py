import unittest
from pathlib import Path
from itertools import permutations, product

HERE: Path = Path(__file__).parent
SMALL_INPUT: Path = HERE / "small_input.txt"
SMALL_INPUT_PART_2: Path = HERE / "small_input_2.txt"
INPUT: Path = HERE / "input.txt"


def read_lines(path: Path) -> list[str]:
    """One string per input line, without the trailing newline."""
    return path.read_text(encoding="utf-8").strip().splitlines()


print(read_lines(SMALL_INPUT))


def required_colours_positions(barcode: str):
    return [(i, color) for i, color in enumerate(barcode) if color != "?"]


def colors_in_barcode(barcode: str):
    return {color for color in barcode if color != "?"}


def is_valid_barcode(suggested_barcode: str, color_positions_in_barcode: list[tuple[int, str]]):
    # this is from large input (calculate later) just to 10 times repeate sequence
    longest_barcode_char = 10
    repeated_barcode: str = suggested_barcode * longest_barcode_char
    for color_position, color in color_positions_in_barcode:
        if repeated_barcode[color_position] != color:
            return False
    return True


def list_of_colors_permutations_in_barcode(set_of_colors_in_barcode: set[str], number_of_instructions: int = None) -> list[str]:
    return ["".join(barcode) for barcode in permutations(set_of_colors_in_barcode, number_of_instructions)]


# first version of solving first part (brute force),  check each combination and if not found increase number of instructions by 1
def minimum_instructions_for_valid_barcode(barcode: str) -> int | bool:
    set_of_colors_in_barcode = colors_in_barcode(barcode)
    if set_of_colors_in_barcode == set():
        return 1
    for number_of_instructions in range(int(len(barcode))):
        # product always add one more color to barcode so each iteration we get + 1
        for next_color in ["".join(e) for e in product(set_of_colors_in_barcode, repeat=number_of_instructions)]:
            list_off_all_possible_colors = list(set_of_colors_in_barcode) + (list(next_color))
            # get all possible combinations with list of suggested colors
            current_set_of_combinations = ["".join(e) for e in permutations(list_off_all_possible_colors)]
            for combination in current_set_of_combinations:
                # if valid get the barcode
                if is_valid_barcode(combination, required_colours_positions(barcode)):
                    return number_of_instructions + len(set_of_colors_in_barcode)

    return False


# first implementation of first part brute force solution
def part_1(path: Path) -> int | str:
    return sum(minimum_instructions_for_valid_barcode(barcode) for barcode in read_lines(path))


# input part 1 too low: 7701
# input part 1 with added problematic 8 try 7709 still too low

# the key thing in this function is to have the same color on the same position in chunk or ? which can be any color
# just check if all chunks have the same color on the same index in chunk or ? 
def compare_barcodes_chunks(barcodes_chunks: list[str]) -> bool:
    length_of_chunk = len(barcodes_chunks[0])
    for i in range(length_of_chunk):
        color_accumulator = []
        # skip last chunk because this won't be the same length
        for barcode_chunk in barcodes_chunks:
            if len(barcode_chunk) < length_of_chunk:
                # add ? to last chunk not to have index out of range
                barcode_chunk = barcode_chunk + "?" * (length_of_chunk - len(barcode_chunk))
            color_accumulator.append(barcode_chunk[i])
        # if remove ? check if we have just one or less different colors in the same position 
        if not len(set(color_accumulator) - set("?")) <= 1:
            return False
    return True


# print("compare_barcodes_chunks: ", compare_barcodes_chunks(['rro???g?g?????r?', '??????g???yy?v?o', '???vb?g???y??v?o', 'r????r?o????????', 'r??v?r']))

def chunk_barcode(giant_barcode: str, number_of_char_in_chunk: int) -> list[str]:
    chunk_accumulator = []
    for chunk_size_index in range(0, len(giant_barcode), number_of_char_in_chunk):
        chunk_accumulator.append(giant_barcode[chunk_size_index: chunk_size_index + number_of_char_in_chunk])
    return chunk_accumulator


# print("chunk_giant_barcode: ", chunk_giant_barcode("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", 16))

def part_2(path: Path) -> int | bool:
    one_giant_barcode = "".join(read_lines(path))
    for number_of_char_in_chunk in range(1, len(one_giant_barcode)):
        giant_barcode_chunked = chunk_barcode(one_giant_barcode, number_of_char_in_chunk)
        if compare_barcodes_chunks(giant_barcode_chunked):
            return number_of_char_in_chunk
    return False


# more elegant solution for part 1 reusing approach from part 2
def part_1(path: Path) -> int | str:
    sum_minimum_barcode = 0
    for barcode in read_lines(path):
        # was buggy ... need to go from first just one required instruction to all (last one not repeating at all
        for number_of_char_in_chunk in range(1, len(barcode) + 1):
            barcode_chunked = chunk_barcode(barcode, number_of_char_in_chunk)
            if compare_barcodes_chunks(barcode_chunked):
                sum_minimum_barcode += number_of_char_in_chunk
                break

    return sum_minimum_barcode


print("Part 1: ", part_1(INPUT))
print("Part 2: ", part_2(INPUT))


class TestFunctions(unittest.TestCase):
    def test_minimum_instructions_for_valid_barcode(self):
        self.assertEqual(minimum_instructions_for_valid_barcode("????"), 1)
        self.assertEqual(minimum_instructions_for_valid_barcode("??b?????"), 1)
        self.assertEqual(minimum_instructions_for_valid_barcode("?rv"), 2)
        self.assertEqual(minimum_instructions_for_valid_barcode("??bg?v??"), 4)
        self.assertEqual(minimum_instructions_for_valid_barcode("o??v???y"), 5)
        self.assertEqual(minimum_instructions_for_valid_barcode("g?o"), 3)
        self.assertNotEqual(minimum_instructions_for_valid_barcode("?yy?oo?"), 0)

    def test_part_1(self) -> None:
        self.assertEqual(part_1(SMALL_INPUT), 16)
        self.assertEqual(part_1(INPUT), 8066)

    def test_part_2(self) -> None:
        self.assertEqual(part_2(SMALL_INPUT_PART_2), 16)
        self.assertEqual(part_2(INPUT), 1959)


if __name__ == "__main__":
    print("First part: ", part_1(INPUT))
    print("Second part: ", part_2(INPUT))
