"""
i need dictionary which has key - joltage light and value which buttons affect this light ( by index - button which has first light in press to this affect first light on jolage 
for this approach i need calculation of impact one button has len button with number of possible max presses based on dictionary

"""
import math
from collections import defaultdict
from functools import lru_cache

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
            factory_machines_manual.append((light_diagram, tuple(button_wiring), tuple(joltage_requirements)))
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

# is it possible to finish from this joltage and reach 0 joltage level on each light
def joltage_reachable(max_pressed_buttons:list, joltage_levels: tuple):
    light_pressed = defaultdict(int)
    for button_pressed, button in max_pressed_buttons:
        for light in button:
            light_pressed[light] += button_pressed
    for i in range(len(joltage_levels)):
        # if a combination of all maxed pressed light is lower than joltage this is not valid joltage (can't finish from here)
        if light_pressed[i] < joltage_levels[i]:
            return False
    return True

print(joltage_reachable([(22, (0, 1, 2, 3, 6)), (31, (1, 3)), (23, (2, 3)), (22, (0, 1, 2, 5, 6, 7)), (31, (4, 6, 7)), (22, (0, 1, 3, 4, 6, 7)),
     (31, (1, 3, 7)), (29, (3, 4, 5)), (29, (3, 5)), (31, (1,))], (22, 31, 23, 55, 31, 29, 35, 36)))
# implement main logic script for getting impact list sorted by biggest options for valid presses in one cycle
# calculate impact from len(button) and number of presses to this button

# i will need to calculate the impact of each button (how many times can be pressed * how many lights each button turn on len(button))
# i should take only the smallest number from one button (like one button effect multiple lights in joltage levels - take joltage levels minimal number)
# this function return list of all buttons which has biggest impact first
#
                    
def calculate_each_button_impact(button_wiring_shema: tuple, joltage_levels: tuple) -> list[
    tuple[int, tuple[int]]] | bool:

    # button_wiring_shema_in_dict = get_buttons_dictionary_by_lights(button_wiring_shema)
    buttons_with_impact_numbers = []
    buttons_max_pressed = []
    for button in button_wiring_shema:
        min_light_joltage = math.inf
        for light in button:
            calculate_joltage_for_particular_light = joltage_levels[light]
            if calculate_joltage_for_particular_light < min_light_joltage:
                min_light_joltage = calculate_joltage_for_particular_light
        # you get how many presses can possible this button do from joltage levels (if joltage level for (0,) is 5 and this is smallest joltage than return this min
        # iterate from this min for each button that you get all possible joltage levels
        buttons_max_pressed.append((min_light_joltage, button))
        for each_joltage_level in range(1, min_light_joltage + 1):
            # i just decided to take len(button) * len(button) for len to have bigger impact - it is important that buttons that effect multiple lights to try first
            # this is just my practical decision - it may be bugged?
            buttons_with_impact_numbers.append((each_joltage_level * len(button) ** 2, button))

    # if you can't press as many times as joltage on each light from all buttons together than this is not valid joltage
    # if there is no candidate - dead end
    if not buttons_with_impact_numbers or not joltage_reachable(buttons_max_pressed, joltage_levels):
        # print(f"can't complete from this joltage: {joltage_levels}")
        return False
    else:
        # i return sorted impact (from this you can calculate button pressed (impact / len(button) ** 2) and actual button
        return sorted(buttons_with_impact_numbers)[::-1]


print(calculate_each_button_impact(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((3, 5, 4, 7))))
print(calculate_each_button_impact(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((8, 0, 1, 1))))

def calculate_next_step(button_wiring_shema: tuple[tuple[int]], joltage_levels_with_n: tuple[tuple, int]):
    joltage_level_with_all_children = {}
    new_joltage_with_button_pressed = []
    joltage_levels, n = joltage_levels_with_n
    # first get list of sorted impact buttons on current button_wiring_shema and current joltage_levels
    buttons_with_presses_impact_list = calculate_each_button_impact(button_wiring_shema, joltage_levels)
    if buttons_with_presses_impact_list:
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
            # check if it is possible to finish in (0,0,0,0)
            # figure out how to know this??
            new_joltage_with_button_pressed.append((tuple(new_joltage_levels), press_button_n_times + n))
        joltage_level_with_all_children[(tuple(joltage_levels), n)] = new_joltage_with_button_pressed
        return joltage_level_with_all_children
    return False

print(calculate_next_step(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((3, 5, 4, 7), 0)))
print(calculate_next_step(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((3, 0, 4, 2), 5)))
print(calculate_next_step(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((0, 0, 1, 2), 8)))
print(calculate_next_step(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((3, 0, 4, 0), 7)))
print(calculate_next_step(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((11, 3, 1, 1), 17)))
print(calculate_next_step(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((8, 0, 1, 1), 20)))
print(calculate_next_step(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((8, 0, 0, 0), 21)))
print()
print(calculate_next_step(((0, 1), (2, 3), (1,), (1, 2, 3)), ((0, 3, 12, 12), 12)))
print(calculate_next_step(((0, 1), (2, 3), (1,), (1, 2, 3)), ((0, 3, 0, 0), 24)))
print(calculate_next_step(((0, 1), (2, 3), (1,), (1, 2, 3)), ((0, 0, 0, 0), 27)))
print(calculate_next_step(((0, 1), (2, 3), (1,), (1, 2, 3)), ((0, 3, 8, 8), 16)))

def all_paths(button_wiring_shema: list[tuple[int]], joltage_levels_with_n: tuple[tuple, int], all_joltage = [], visited=set()):
    # if joltage_levels_with_n in visited:
    #     return all_joltage
    if joltage_levels_with_n[0] == (0,) * len(joltage_levels_with_n[0]):
        # print(all_joltage)
        return all_joltage
    list_of_all_children = calculate_next_step(button_wiring_shema, joltage_levels_with_n)
    if not list_of_all_children:
        return all_joltage
    else:
        for children in list_of_all_children[joltage_levels_with_n]:
            visited.add(children)
            all_joltage.extend(children)
            all_paths(button_wiring_shema, children)
            
            
        
# print(all_paths([(3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)], ((3, 5, 4, 7), 0)))

def simple_recursion(button_wiring_shema: list[tuple[int]], joltage_levels_with_n: tuple[tuple, int],lst=None, visited=None):
    if lst is None:
        lst = []
    if visited is None:
        visited = set()
    print(joltage_levels_with_n)
    if joltage_levels_with_n[0] == (0,) * len(joltage_levels_with_n[0]):
        lst.append(joltage_levels_with_n[1])
        return joltage_levels_with_n[1]
    elif len(lst) == 10:
        return lst
    else:
        if joltage_levels_with_n not in visited:
            visited.add(joltage_levels_with_n)
            for j in calculate_next_step(button_wiring_shema, joltage_levels_with_n)[joltage_levels_with_n]:
                result = (simple_recursion(button_wiring_shema, j, lst, visited))
                if result is not None:
                    return result
        return None

@lru_cache(maxsize=None)
def simple_recursion(button_wiring_shema: tuple[tuple[int]], joltage_levels_with_n: tuple[tuple, int]):

    # print(joltage_levels_with_n)

    # Base case: reached zero state
    if joltage_levels_with_n[0] == (0,) * len(joltage_levels_with_n[0]):
        return joltage_levels_with_n[1]

    # Recursive case
    next_steps = calculate_next_step(button_wiring_shema, joltage_levels_with_n)
    # check only top 10 most impact buttons each iteration
    if next_steps:
            
        for j in next_steps[joltage_levels_with_n][:20]:
            result = simple_recursion(button_wiring_shema, j)
            if result is not None:  # Fixed: handles 0 correctly
                return result  # Fixed: return actual result

    return None  # Explicitly return None if no path found

print(simple_recursion(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((3, 5, 4, 7), 0)))
print(simple_recursion(((0, 1), (2, 3), (1,), (1, 2, 3)), ((12, 15, 12, 12), 0)))
# i get None for this bigger set - joltage
print(calculate_next_step(((0, 1, 2, 3, 6), (1, 3), (2, 3), (0, 1, 2, 5, 6, 7), (4, 6, 7), (0, 1, 3, 4, 6, 7), (1, 3, 7), (3, 4, 5), (3, 5), (1,)), ((22, 31, 23, 55, 31, 29, 35, 36), 0)))
print(simple_recursion(((0, 1, 2, 3, 6), (1, 3), (2, 3), (0, 1, 2, 5, 6, 7), (4, 6, 7), (0, 1, 3, 4, 6, 7), (1, 3, 7), (3, 4, 5), (3, 5), (1,)), ((22, 31, 23, 55, 31, 29, 35, 36), 0)))
# print(simple_recursion(((2, 4, 9), (0, 2, 3, 4, 5, 6, 7, 8), (0, 1, 3), (2, 3, 7, 8), (0, 1, 2, 6, 8), (4, 5), (0, 3, 5, 6, 9), (1, 5, 7, 8), (1, 2, 3, 4, 8), (0, 1, 2, 4, 5, 6, 9), (0, 1, 2, 3, 4, 6, 9)), ((239, 247, 254, 255, 237, 25, 219, 21, 34, 228), 0)))

def part_2(file_name):
    count_button_presses = 0
    list_of_n = []
    for light_diagram, button_wiring, joltage_requirements in read_lines(file_name):
        # here you add from main recursive function for each line...
        get_min_presses_for_each_line =  simple_recursion(button_wiring, (joltage_requirements, 0))
        if get_min_presses_for_each_line:
            count_button_presses += get_min_presses_for_each_line
            list_of_n.append(get_min_presses_for_each_line)
        else:
            print((button_wiring, joltage_requirements))
    return count_button_presses, list_of_n

print(part_2(s))
if __name__ == "__main__":
    small_input = read_lines(s)
    large_input = read_lines(l)
    # print(large_input)
    # print(small_input)
    # print(large_input)
    # print("Second part: ", part_2(s))
    # print("Second part: ", part_2(l))



# part 2 too low:
# 12482
# 12552

# part 2 too high:
# 15552