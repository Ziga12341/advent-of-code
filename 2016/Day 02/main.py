import unittest
from collections import Counter

s = "small_input.txt"
l = "input.txt"

direction_change = {"U": (0, -1),
                    "D": (0, 1),
                    "R": (1, 0),
                    "L": (-1, 0)
                    }

# we go buy index
# [0, 1, 2]
# [0, 1, 2]
# [0, 1, 2]

# the idea is to change position only if we can

# [1, 2, 3],
# [4, 5, 6],
# [7, 8, 9]

position = [[1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]]
# it should go y and then x

# this is for mapping back from buttons to position of button
buttons_to_positions = {1: (0, 0),
                        2: (1, 0),
                        3: (2, 0),
                        4: (0, 1),
                        5: (1, 1),
                        6: (2, 1),
                        7: (0, 2),
                        8: (1, 2),
                        9: (2, 2)
                        }

# PART 2
buttons_position_part_2 = {
    "1": (2, 0),
    "2": (1, 1),
    "3": (2, 1),
    "4": (3, 1),
    "5": (0, 2),
    "6": (1, 2),
    "7": (2, 2),
    "8": (3, 2),
    "9": (4, 2),
    "A": (1, 3),
    "B": (2, 3),
    "C": (3, 3),
    "D": (2, 4)
}

positions_to_buttons_part_2 = {position: button for button, position in buttons_position_part_2.items()}


# ---
# idea for implementation of part 2
# for part 2 i can do 5 * 5 grid which will have buttons to position and positions to buttons dict... and i just look if next position is valid (is in positions to buttons)
# if it is not than not possible t move stay where you are... wen you at the end of inner loop jus make look so you see which number you are
# ---

def read_lines(file_name: str) -> list:
    with open(file_name, "r", encoding="utf-8") as file:
        return [line.strip() for line in file]


# need to use y first and than x in position[y][x]
# if there is possible to change position change it... return a value
def next_step(direction: str, previous_button_pressed: int = 5):
    x0, y0 = buttons_to_positions[previous_button_pressed]
    x1, y1 = direction_change[direction]
    x_new = x0 + x1
    y_new = y0 + y1
    if 0 <= x_new <= 2 and 0 <= y_new <= 2:
        return position[y_new][x_new]
    return position[y0][x0]


def next_step_part_2(direction: str, previous_button_pressed: str = "5") -> str:
    x0, y0 = buttons_position_part_2[previous_button_pressed]
    x1, y1 = direction_change[direction]
    x_new = x0 + x1
    y_new = y0 + y1
    if (x_new, y_new) in positions_to_buttons_part_2:
        # return new button position
        return positions_to_buttons_part_2[x_new, y_new]
    return positions_to_buttons_part_2[x0, y0]


small_input: list[str] = read_lines(s)
large_input: list[str] = read_lines(l)


def part_1(file_name: str) -> int:
    final_number = ""
    # starting number; each iteration start where you stayed
    current_button = 5
    for line in read_lines(file_name):
        for direction in line:
            current_button = next_step(direction, current_button)
        final_number += str(current_button)
    return int(final_number)


def part_2(file_name):
    final_buttons = ""
    # starting number; each iteration start where you stayed
    current_button = "5"
    for line in read_lines(file_name):
        for direction in line:
            current_button = next_step_part_2(direction, current_button)
        final_buttons += current_button
    return final_buttons


print("First part: ", part_1(l))
print("Second part: ", part_2(l))


class TestFunctions(unittest.TestCase):
    def setUp(self):
        self.small_input: list[str] = read_lines(s)
        self.s = "small_input.txt"
        self.l = "input.txt"

    def test_next_step(self):
        self.assertEqual(next_step("R", 6), 6)
        self.assertEqual(next_step("U"), 2)
        self.assertEqual(next_step("L", 9), 8)

    def test_part_1(self):
        self.assertEqual(part_1(self.s), 1985)
        self.assertEqual(part_1(self.l), 18843)

    def test_part_2(self):
        self.assertEqual(part_2(self.s), "5DB3")
        self.assertEqual(part_2(self.l), "67BB9")
