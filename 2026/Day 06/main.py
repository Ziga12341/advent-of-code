import unittest
from pathlib import Path
from collections import defaultdict
from math import sqrt

HERE: Path = Path(__file__).parent
SMALL_INPUT: Path = HERE / "small_input.txt"
INPUT: Path = HERE / "input.txt"


def read_lines(path: Path):
    with open(path, "r", encoding="utf-8") as file:
        lights_connection = defaultdict(set)
        for line in file:
            list_of_all_lights_in_line = (line.strip().split("-"))
            first_light = int(list_of_all_lights_in_line[0])
            list_of_all_connected_lights = {int(light) for light in (list_of_all_lights_in_line[1].strip().split(","))}
            lights_connection[first_light] = list_of_all_connected_lights
        return lights_connection


def merge_lights_map_in_both_directions(path: Path):
    initial_light_connection = read_lines(path)
    reverse_lights_connection = defaultdict(set)
    merged_lights_connection = defaultdict(set)
    for first_light, set_of_all_connected_lights in initial_light_connection.items():
        merged_lights_connection[first_light] = set_of_all_connected_lights
        for connected_light in set_of_all_connected_lights:
            reverse_lights_connection[connected_light].add(first_light)
    for reverse_light, set_of_reversed_lights in reverse_lights_connection.items():
        merged_lights_connection[reverse_light] = set_of_reversed_lights.union(initial_light_connection[reverse_light])

    return merged_lights_connection


big_input_map = merge_lights_map_in_both_directions(INPUT)


def only_middle_trees_with_4_neighbours(path: Path):
    return {tree: set_of_neighbour_trees for tree, set_of_neighbour_trees in
            merge_lights_map_in_both_directions(path).items() if len(set_of_neighbour_trees) == 4}


# thw whole point of this function is to go from one corner to another one step by step and only get next neighbours of the whole diagonale
def find_diagonal_neighbour(path: Path, starting_light: int, set_of_starting_neighbours: set[int],
                            previous_light_neighbour_ids=None) -> tuple | bool:
    if previous_light_neighbour_ids is None or previous_light_neighbour_ids == set_of_starting_neighbours:
        previous_light_neighbour_ids = set()
    # optimization to go only over middle once with 4 neighbours... because diagonal goes only in middle
    merged_lights_map_only_middle = only_middle_trees_with_4_neighbours(path)

    for light, set_of_connected_lights in merged_lights_map_only_middle.items():
        set_of_starting_neighbours = set_of_starting_neighbours - previous_light_neighbour_ids
        # check in which next light we have both of them in merged map of light... that means we are moving diagonally to center
        if set_of_starting_neighbours.intersection(
                set_of_connected_lights) == set_of_starting_neighbours and starting_light != light:
            if len(merged_lights_map_only_middle[light] - set_of_starting_neighbours) == 2:
                return light, merged_lights_map_only_middle[light] - set_of_starting_neighbours

    return False


def part_1(path: Path) -> int:
    merged_lights_map = merge_lights_map_in_both_directions(path)
    # calculate how many of lights in one side... sqrt the length of all parts
    length_of_one_side_of_grid = sqrt(len(merged_lights_map))

    # take only one corner to start from
    corner_light_id, set_of_connected_lights_id = [(light, set_of_connected_lights) for light, set_of_connected_lights in merged_lights_map.items() if len(set_of_connected_lights) == 2][0]
    count_steps = 0
    collect_neighbours_lights_id_on_diagonal = [set_of_connected_lights_id]
    collect_lights_id_on_diagonal = [corner_light_id]
    # print(find_diagonal_neighbour(path, corner_light_id, set_of_connected_lights_id))
    next_light_id = corner_light_id
    neighbours_of_in_next_light = set_of_connected_lights_id
    # 39 steps to come to an end in big input
    while count_steps < length_of_one_side_of_grid - 2:
        count_steps += 1
        previous_light_neighbours = set()
        if len(collect_neighbours_lights_id_on_diagonal) > 1:
            previous_light_neighbours = collect_neighbours_lights_id_on_diagonal[-2]
        next_light_id, next_light_diagonal_neighbours = find_diagonal_neighbour(path, next_light_id, neighbours_of_in_next_light, previous_light_neighbours)
        collect_lights_id_on_diagonal.append(next_light_id)
        # check how many neighbour lights do next light has
        neighbours_of_in_next_light = next_light_diagonal_neighbours
        collect_neighbours_lights_id_on_diagonal.append(neighbours_of_in_next_light)

    # print("collect_lights_id_on_diagonal: ", collect_lights_id_on_diagonal)
    # take the middle one from saved lights in diagonal
    return collect_lights_id_on_diagonal[round(length_of_one_side_of_grid // 2)]


print("Part 1: ", part_1(INPUT))

# printed all path for diagonale ... starting always from different corner - see 397 in the middle
# another0: [300, 1525, 410, 627, 872, 564, 995, 604, 581, 472, 422, 1131, 670, 920, 1565, 1346, 1197, 927, 913, 1174, 397, 1208, 560, 825, 1577, 89, 160, 1251, 595, 580, 1141, 848, 671, 562, 883, 251, 835, 843, 974, 155]
# another1: [491, 855, 757, 707, 97, 1448, 411, 1259, 425, 68, 341, 1652, 203, 1206, 808, 72, 692, 1176, 1660, 1016, 397, 65, 144, 831, 541, 434, 283, 804, 834, 1114, 696, 1077, 1139, 1109, 360, 1231, 1162, 1129, 589, 337]
# another2: [1216, 155, 974, 843, 835, 251, 883, 562, 671, 848, 1141, 580, 595, 1251, 160, 89, 1577, 825, 560, 1208, 397, 1174, 913, 927, 1197, 1346, 1565, 920, 670, 1131, 422, 472, 581, 604, 995, 564, 872, 627, 410, 1525]
# another3: [154, 337, 589, 1129, 1162, 1231, 360, 1109, 1139, 1077, 696, 1114, 834, 804, 283, 434, 541, 831, 144, 65, 397, 1016, 1660, 1176, 692, 72, 808, 1206, 203, 1652, 341, 68, 425, 1259, 411, 1448, 97, 707, 757, 855]


print("----")


def part_2(lines: list[str]) -> int | str:
    ...


# 
# 

class TestFunctions(unittest.TestCase):
    def setUp(self) -> None:
        self.small: list[str] = read_lines(SMALL_INPUT)
        self.large: list[str] = read_lines(INPUT)

    def test_part_1(self) -> None:
        self.assertEqual(part_1(SMALL_INPUT), 6)
        self.assertEqual(part_1(INPUT), 397)

    def test_part_2(self) -> None:
        self.assertEqual(part_2(self.small), None)


if __name__ == "__main__":
    puzzle_input: list[str] = read_lines(INPUT)
    print("First part: ", part_1(puzzle_input))
    print("Second part: ", part_2(puzzle_input))
