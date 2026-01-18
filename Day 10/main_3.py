"""
i need dictionary which has key - joltage light and value which buttons affect this light ( by index - button which has first light in press to this affect first light on jolage 
for this approach i need calculation of impact one button has len button with number of possible max presses based on dictionary

"""
import math
from collections import defaultdict

s = "small_input.txt"
l = "input.txt"


# put this into true false list from string: #.#.###.
def indicator_lights_diagram_mapper(str_indicator_light_diagram: str) -> list[bool]:
    # if indicator light is ON change with true
    return [char == "#" for char in str_indicator_light_diagram]


# put button wiring into tuples
# example:  (4,6,7) (1,5) (1,2,3,5) (0,1,3,4,6,7) (0,4,6) (2,4) (1,3,4) (2,3,4,5,6,7) (0,3) 
def button_wiring_into_list_of_tuples(str_button_wiring_schematics: str):
    return [tuple(int(button_lights) for button_lights in single_button[1:-1].split(',')) for single_button in
            str_button_wiring_schematics.split(" ")[1:-1]]


def read_lines(file_name: str) -> list:
    with open(file_name, "r", encoding="utf-8") as file:
        factory_machines_manual = []
        for line in file:
            light_diagram, button_and_joltage = line.strip().split("]")
            light_diagram = (light_diagram.split('[')[1])
            light_diagram = indicator_lights_diagram_mapper(light_diagram)
            button_wiring, joltage_requirements = button_and_joltage.split('{')
            button_wiring = button_wiring_into_list_of_tuples(button_wiring)
            joltage_requirements = [int(str_number) for str_number in joltage_requirements[:-1].split(",")]
            factory_machines_manual.append((light_diagram, button_wiring, joltage_requirements))
    return factory_machines_manual

# ---- reading lines above ---

# each joltage level (light) is key, values are set of buttons that affect this joltage level (light)
def get_buttons_dictionary_by_lights(button_wiring_shema: list[tuple[int]]):
    dict_of_buttons_by_lights = defaultdict(set)
    for button in button_wiring_shema:
        for light in button:
            dict_of_buttons_by_lights[light].add(button)
    return dict_of_buttons_by_lights

print(get_buttons_dictionary_by_lights([(3,), (3,), (3,), (3,), (3,), (1, 3), (2,), (0, 2), (0, 1)]))

# implement main logic script for getting impact list sorted by biggest options for valid presses in one cycle
# calculate impact from len(button) and number of presses to this button

# i will need to calculate the impact of each button (how many times can be pressed * how many lights each button turn on len(button))
# i should take only the smallest number from one button (like one button effect multiple lights in joltage levels - take joltage levels minimal number)
# this function return list of all buttons which has biggest impact first
#
                    
def calculate_each_button_impact(button_wiring_shema: list[tuple[int]], joltage_levels: list[int]) -> list[
    tuple[int, tuple[int]]]:
    # button_wiring_shema_in_dict = get_buttons_dictionary_by_lights(button_wiring_shema)
    buttons_with_impact_numbers = []
    for button in button_wiring_shema:
        min_light_joltage = math.inf
        for light in button:
            calculate_joltage_for_particular_light = joltage_levels[light]
            if calculate_joltage_for_particular_light < min_light_joltage:
                min_light_joltage = calculate_joltage_for_particular_light
        # you get how many presses can possible this button do from joltage levels (if joltage level for (0,) is 5 and this is smallest joltage than return this min
        # iterate from this min for each button that you get all possible joltage levels
        for each_joltage_level in range(1, min_light_joltage + 1):
            # i just decided to take len(button) * len(button) for len to have bigger impact - it is important that buttons that effect multiple lights to try first
            # this is just my practical decision - it may be bugged?
            buttons_with_impact_numbers.append((each_joltage_level * len(button) ** 2, button))

        # buttons_with_impact_numbers.append((min_light_joltage * len(button) ** 2, button))
    # i return sorted impact (from this you can calculate button pressed (impact / len(button) ** 2) and actual button 
    return sorted(buttons_with_impact_numbers)[::-1]

print('calculate_each_button_impact', calculate_each_button_impact([(3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)], [3, 5, 4, 7]))


# main recursive function which process each line and get min presses
def subtract_joltage_from_best_impact_button_x_presses(button_wiring_shema: list[tuple[int]], joltage_levels: list[int], n=0):
    # first get list of sorted impact buttons on current button_wiring_shema and current joltage_levels
    buttons_with_presses_impact_list = calculate_each_button_impact(button_wiring_shema, joltage_levels)
    # base case
    if all(joltage_level == 0 for joltage_level in joltage_levels) or len(buttons_with_presses_impact_list) == 0:
        # we found winner
        # print(n)
        return n

    else:
        for impact_number, button in buttons_with_presses_impact_list:
            press_button_n_times = impact_number // len(button) ** 2 
            # calculate new joltage levels
            # need to subtract from joltage based on impact list
            new_joltage_levels = []
            for joltage_index, joltage_level in enumerate(joltage_levels):
                if joltage_index in button:
                    new_joltage_levels.append(joltage_level - press_button_n_times)
                else:
                    new_joltage_levels.append(joltage_level)
            
            # i do not need to care of removing buttons from wiring diagram because if one joltage is 0 this will handle impact function 
            # process recursion
            return subtract_joltage_from_best_impact_button_x_presses(button_wiring_shema, new_joltage_levels, n + press_button_n_times)
        return None

# print(subtract_joltage_from_best_impact_button_x_presses([(3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)], [3, 5, 4, 7]))
print(subtract_joltage_from_best_impact_button_x_presses([(0, 1, 2, 3, 6), (1, 3), (2, 3), (0, 1, 2, 5, 6, 7), (4, 6, 7), (0, 1, 3, 4, 6, 7), (1, 3, 7), (3, 4, 5), (3, 5), (1,)], [22, 31, 23, 55, 31, 29, 35, 36]))

def part_2(file_name):
    count_button_presses = 0
    list_of_n = []
    for light_diagram, button_wiring, joltage_requirements in read_lines(file_name):
        # here you add from main recursive function for each line...
        get_min_presses_for_each_line =  subtract_joltage_from_best_impact_button_x_presses(button_wiring, joltage_requirements)
        if get_min_presses_for_each_line:
            count_button_presses += get_min_presses_for_each_line
            list_of_n.append(get_min_presses_for_each_line)
        else:
            print((button_wiring, joltage_requirements))
    return count_button_presses, list_of_n


def any_n_lower_than_lowest_possible(file_name):
    for lines, n in zip(read_lines(file_name), part_2(file_name)[-1]):
        light_diagram, button_wiring, joltage_requirements = lines
        if max(joltage_requirements) > n and n != max(joltage_requirements):
            print("something really wrong")
            print(joltage_requirements, max(joltage_requirements), n)


print(any_n_lower_than_lowest_possible(l))

# 
# def test_part_2():
#     assert part_2(s) == 33


if __name__ == "__main__":
    small_input = read_lines(s)
    large_input = read_lines(l)
    # print(small_input)
    # print(large_input)
    print("Second part: ", part_2(s))
    print("Second part: ", part_2(l))



# part 2 too low:
# 12482
# 12552
# 12493

# part 2 too high:
# 15552

# part 2 not right:
# 12791