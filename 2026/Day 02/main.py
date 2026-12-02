import unittest
from pathlib import Path
from collections import defaultdict

HERE: Path = Path(__file__).parent
SMALL_INPUT: Path = HERE / "small_input.txt"
INPUT: Path = HERE / "input.txt"
WAYPOINTS: str = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"


def map_waypoints(waypoint_path):
    waypoints_mapper = defaultdict(list)
    for i, waypoint in enumerate(waypoint_path):
        if waypoint not in waypoints_mapper:
            # took next 5 colors in right order
            waypoints_mapper[waypoint] = waypoint_path[1 + i:6 + i]
    return waypoints_mapper


print(map_waypoints(WAYPOINTS))


def read_robots_program(path: Path) -> str:
    """One string per input line, without the trailing newline."""
    return path.read_text(encoding="utf-8").strip()


print(read_robots_program(SMALL_INPUT))


def part_1(robots_program: str, current_position: str = "r") -> int:
    robot_travel_distance = 0
    # program_update_start_with_red = 
    for color in robots_program:

        current_position_mapper = map_waypoints(WAYPOINTS)[current_position]
        # case where you go to the same color
        if color not in current_position_mapper:
            robot_travel_distance += 6
        else:
            # add to travel as much as index far from key plus 1
            robot_travel_distance += current_position_mapper.index(color) + 1
            current_position = color
    return robot_travel_distance


print(part_1(read_robots_program(INPUT)))


def part_2(lines: str) -> int:
    ...


class TestFunctions(unittest.TestCase):
    def setUp(self) -> None:
        self.small: str = read_robots_program(SMALL_INPUT)
        self.large: str = read_robots_program(INPUT)

    def test_part_1(self) -> None:
        self.assertEqual(part_1(self.small), 16)
        self.assertEqual(part_1("roygbv"), 11)
        self.assertEqual(part_1("vbgyor"), 30)
        self.assertEqual(part_1("vvvvvv"), 35)
        self.assertEqual(part_1(self.large), 3225)

    def test_part_2(self) -> None:
        self.assertEqual(part_2(self.small), None)


if __name__ == "__main__":
    puzzle_input: str = read_robots_program(INPUT)
    print("First part: ", part_1(puzzle_input))
    print("Second part: ", part_2(puzzle_input))
