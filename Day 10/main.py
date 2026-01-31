import math
from collections import defaultdict
from functools import lru_cache
from collections import Counter

s = "small_input.txt"
l = "input.txt"

# put this into true false list from string: #.#.###.
def indicator_lights_diagram_mapper(str_indicator_light_diagram: str) -> list[bool]:
    # if indicator light is ON change with true
    return [char == "#" for char in str_indicator_light_diagram]


# put button wiring into tuples
# example:  (4,6,7) (1,5) (1,2,3,5) (0,1,3,4,6,7) (0,4,6) (2,4) (1,3,4) (2,3,4,5,6,7) (0,3) 
def button_wiring_into_list_of_tuples(str_button_wiring_schematics: str):
    # first remove additional " " at beginning and end
    # remove ( and ) form button
    # put ints into tuple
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


# loop O(n * 2^n)
# each combination
# get each combination from single button
def create_all_combination_of_button_wiring_schematics(button_wiring_schematics: list[tuple[int]]) -> list[list[tuple[int]]]:
    all_wiring_combination = [[]]
    for single_button in button_wiring_schematics:
        one_combination_of_button_shema = []
        for combo in all_wiring_combination:
            one_combination_of_button_shema.append(combo + [single_button])
        all_wiring_combination.extend(one_combination_of_button_shema)
        
    # remove first empty element end sort all combination by length of buttons in one combination (smaller first)
    return sorted(all_wiring_combination[1:], key=len)


print(create_all_combination_of_button_wiring_schematics(['a', 'b', 'c']))
print("create_all_combination_of_button_wiring_schematics: ",create_all_combination_of_button_wiring_schematics([(3,),(3,),(3,), (1, 3),  (1, 3),  (1, 3),  (2, 3), (2, 3), (2, 3)]))


# from one combination get what indicator lights would turn on in true / false format [false, true, true, false]
# compare this to initial indicator light diagram
def compare_initial_indication_lights_with_turn_on_from_shema_combination(initial_indicator_lights: list[bool],
                                                                          one_combination_of_button_shema: list[tuple[int]]):
    dynamic_shema_indicator_lights = [0] * len(initial_indicator_lights)
    for button in one_combination_of_button_shema:
        for lights_on in button:
            dynamic_shema_indicator_lights[lights_on] += 1
    # if odd number on particular light return True if even make this light False (turn on)
    # if we get the same as initial indicator return True
    return [light_number % 2 != 0 for light_number in dynamic_shema_indicator_lights] == initial_indicator_lights


# for each line get all possible wiring combinations with all buttons (sorted by number of buttons) add len of buttons to sum and break inner loop
def part_1(file_name):
    count_button_presses = 0
    for light_diagram, button_wiring, joltage_requirements in read_lines(file_name):
        all_wiring_combination = create_all_combination_of_button_wiring_schematics(button_wiring)
        for wiring_combination in all_wiring_combination:
            if compare_initial_indication_lights_with_turn_on_from_shema_combination(light_diagram, wiring_combination):
                count_button_presses += len(wiring_combination)
                break
    return count_button_presses
# from shema you get joltage combination - which lights are on
def lights_on_from_shema_combination(joltage_levels: list[int],
                                                                          one_combination_of_button_shema: list[tuple[int]]):
    dynamic_shema_indicator_lights = [0] * len(joltage_levels)
    for button in one_combination_of_button_shema:
        for lights_on in button:
            dynamic_shema_indicator_lights[lights_on] += 1
    return dynamic_shema_indicator_lights
print(lights_on_from_shema_combination([3,5,4,7], [(3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)]))

# if new shema meet joltage lever return true
def new_shema_and_joltage_levels_the_same(joltage_levels: list[int],
                                                                          one_combination_of_button_shema: list[tuple[int]]):
    return lights_on_from_shema_combination(joltage_levels, one_combination_of_button_shema) == joltage_levels

def all_joltage_level_in_range(joltage_levels: list[int], suggested_light_shema_combination: list[tuple[int]]):
    new_shema_lights_on = lights_on_from_shema_combination(joltage_levels, suggested_light_shema_combination)
    return all(new_shema_lights_on[i] <= joltage_level for i, joltage_level in enumerate(joltage_levels))

print(all_joltage_level_in_range([3, 5, 4, 7], [(3,), (1, 3), (1, 3), (1, 3), (1, 3), (1, 3), (1, 3), (2,), (2, 3), (0, 2), (0, 1)]))
from collections import defaultdict
def get_buttons_dictionary_by_lights(button_wiring_shema: list[tuple[int]]):
    dict_of_buttons_by_lights = defaultdict(set)
    for button in button_wiring_shema:
        for light in button:
            dict_of_buttons_by_lights[light].add(button)
    return dict_of_buttons_by_lights

print(get_buttons_dictionary_by_lights([(3,), (3,), (3,), (3,), (3,), (1, 3), (2,), (0, 2), (0, 1)]))

def valid_combination_by_joltage_index(joltage_levels: list[int], button_wiring_schematics: list[tuple[int]]) -> bool:
    lights_by_index = get_buttons_dictionary_by_lights(button_wiring_schematics)
    for i, joltage_level in enumerate(joltage_levels):
        count_buttons_for_one_joltage_level = 0
        for button in lights_by_index[i]:
            count_buttons_for_one_joltage_level += button_wiring_schematics.count(button)
        if count_buttons_for_one_joltage_level > joltage_level:
            return False
    return True

print(valid_combination_by_joltage_index([3, 5, 4, 7], [(3,), (1, 3), (1, 3), (1, 3), (1, 3), (2,), (2, 3), (0, 2), (0, 1)]))
    
def create_joltage_requirements_all_combination_candidates(joltage_levels: list[int], button_wiring_schematics: list[tuple[int]]) -> list[list[tuple[int]]]:
    all_wiring_combination = [[]]
    for single_button in button_wiring_schematics:
        multi_combination_of_button_shema = []
        for combo in all_wiring_combination:
            new_combination = combo + [single_button]
            # figure out how to skip more new combinations
            # something in logic... 
            if all_joltage_level_in_range(joltage_levels, new_combination) and valid_combination_by_joltage_index(joltage_levels, new_combination):
                multi_combination_of_button_shema.append(new_combination)
        for combination in multi_combination_of_button_shema:
            # TODO: this 1.5 is problem... fix this logically
            if combination not in all_wiring_combination and len(combination) < max(joltage_levels) * 1.5:
                all_wiring_combination.append(combination)
    # remove first empty element end sort all combination by length of buttons in one combination (smaller first)
    return sorted(all_wiring_combination[1:], key=len)


# print(create_joltage_requirements_all_combination_candidates([3, 5, 4, 7], [(3,), (3,), (3,), (3,), (3,), (3,), (1, 3), (1, 3), (1, 3), (1, 3), (2,), (2,), (2,), (2,), (2, 3), (2, 3), (2, 3), (2, 3), (0, 2), (0, 2), (0, 2), (0, 1), (0, 1), (0, 1), (0, 1)]))
# print(len(create_joltage_requirements_all_combination_candidates([3, 5, 4, 7],
#                                                                  [(3,), (3,), (3,), (3,), (3,), (3,), (1, 3), (1, 3), (1, 3),
#                                                                   (1, 3), (2,), (2,), (2,), (2,), (2, 3), (2, 3), (2, 3), (2, 3),
#                                                                   (0, 2), (0, 2), (0, 2), (0, 1), (0, 1), (0, 1), (0, 1)])))
# first_original_shema = [(3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)]
# new_shema = [(3,), (3,), (3,), (3,), (3,), (3,), (1, 3), (1, 3), (1, 3), (1, 3), (2,), (2,), (2,), (2,), (2, 3), (2, 3), (2, 3), (2, 3), (0, 2), (0, 2), (0, 2), (0, 1), (0, 1), (0, 1), (0, 1)]
# first_joltage_levels = [3, 5, 4, 7]
# 
# new_shema = [(3,), (3,), (3,), (3,), (3,), (3,), (1, 3), (1, 3), (1, 3), (1, 3), (2,), (2,), (2,), (2,), (2, 3), (2, 3), (2, 3), (2, 3), (0, 2), (0, 2), (0, 2), (0, 1), (0, 1), (0, 1), (0, 1)]
# first_joltage_levels = [3, 5, 4, 7]

def create_max_combination_of_new_wiring_buttons_for_joltage_levels(joltage_levels: list[int],
                                                                          original_button_wiring_schema: list[tuple[int]]):
    all_possible_buttons = []
    for button in original_button_wiring_schema:
        smallest_possible_in_button = float('inf') # infinity in python
        for indicator_light in button:
            current_joltage_level = joltage_levels[indicator_light]
            if current_joltage_level < smallest_possible_in_button:
                smallest_possible_in_button = current_joltage_level
        for i in range(smallest_possible_in_button):
            all_possible_buttons.append(button)
    return all_possible_buttons

# print(create_max_combination_of_new_wiring_buttons_for_joltage_levels(first_joltage_levels, first_original_shema))
# big_input_first_shema = read_lines(l)[119][1]
# big_input_first_joltage = read_lines(l)[119][2]
# big_input_shema_all_combinations = create_max_combination_of_new_wiring_buttons_for_joltage_levels(big_input_first_joltage, big_input_first_shema)
# print(big_input_first_shema)
# print(big_input_first_joltage)
# print(big_input_shema_all_combinations)
# print("new_shema_and_joltage_levels_the_same()", new_shema_and_joltage_levels_the_same(first_joltage_levels, [(3,), (1, 3), (1, 3), (1, 3), (2, 3), (2, 3), (2, 3), (0, 2), (0, 1), (0, 1)]))
# for candidate in create_joltage_requirements_all_combination_candidates(big_input_first_joltage, big_input_shema_all_combinations):
#     if new_shema_and_joltage_levels_the_same(big_input_first_joltage, candidate):
#         print(candidate)

print("!!!START another approach!!!")

# key point is that i would like to calculate resultat with explersions
# i know how the sum of each joltage integer and i know which buttons are involved in this joltage
# now i will generate expressions

print(get_buttons_dictionary_by_lights([(3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)]))

def calculate_sum_of_button_for_each_light_in_joltage(original_button_wiring_schema: list[tuple[int]], joltage_levels: list[int]):
    each_button_calculation = []
    get_buttons_dict_by_lights = get_buttons_dictionary_by_lights(original_button_wiring_schema)
    for light, set_of_buttons in get_buttons_dict_by_lights.items():
        joltage_in_lights = joltage_levels[light]
        

        for button in set_of_buttons:
            each_button_calculation.append((button, joltage_in_lights, set_of_buttons - {button}))
            print((button, joltage_in_lights, set_of_buttons - {button}))
    
    return each_button_calculation
print(calculate_sum_of_button_for_each_light_in_joltage([(3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)], [3, 5, 4, 7]))
# print(calculate_sum_of_button_for_each_light_in_joltage([(0, 1, 2, 3, 6), (1, 3), (2, 3), (0, 1, 2, 5, 6, 7), (4, 6, 7), (0, 1, 3, 4, 6, 7), (1, 3, 7), (3, 4, 5), (3, 5), (1,)], [22, 31, 23, 55, 31, 29, 35, 36]))
        
# i need i will need to calculate result and i need that is very important to use len max from buttons...
# first try with button that cover as much lights possible... 
# if this completer than except rezultat and set this button with this number of stroke/presses
# i am thinking of recursive approach... i need to have ability to check if for one of "biggest" button
# can have max presses and if this complete... (how i will know if complete?) i need to have expressions for each button
# because i know how many times some button must be pressed i know that it should not exceed the number of lights
# need to track removed from buttons when valid - subtract from light machine configuration

# i will need to calculate impact of each button (how many times can be pressed * how manj lights each button tudn on len(button))
# i should take only smallest number from one button
# this function return list of all buttons which has biggest impact first
def calculate_each_button_impact(button_wiring_shema: list[tuple[int]], joltage_levels: list[int]) -> list[tuple[int, tuple[int]]]:
    button_wiring_shema_in_dict = get_buttons_dictionary_by_lights(button_wiring_shema)
    buttons_with_impact_numbers = defaultdict(list)
    for button_impact_joltage, buttons_in_this_joltage_level in button_wiring_shema_in_dict.items():
        joltage_level = joltage_levels[button_impact_joltage]
        for button in buttons_in_this_joltage_level:
            if button != set():
                buttons_with_impact_numbers[button].append(joltage_level * len(button))
    return sorted([(min(impact_numbers), button) for button, impact_numbers in buttons_with_impact_numbers.items()])[::-1]
    
print('calculate_each_button_impact', calculate_each_button_impact([(3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)], [3, 5, 4, 7]))

# press button n times change dict
# this one return list of tuples which first emenent represent how many joltage left and all buttons that stay in this has impact on joltage
# what should i do with 0 values (remove them?)
# what should i do with negative values?
# should i process in different function this?
def change_wiring_when_button_pressed(button_wiring_shema: list[tuple[int]], joltage_levels: list[int], button_pressed:tuple[int], how_many_presses:int):
    button_wiring_shema_in_dict = get_buttons_dictionary_by_lights(button_wiring_shema)
    button_wiring_with_joltage_minus_button_pressed = []
    new_joltage_levels = joltage_levels
    for button_impact_joltage, buttons_in_this_joltage_level in button_wiring_shema_in_dict.items():
        joltage_level = joltage_levels[button_impact_joltage]
        if button_pressed in buttons_in_this_joltage_level:
            new_buttons_changing_this_light = buttons_in_this_joltage_level - {button_pressed}
            button_wiring_with_joltage_minus_button_pressed.append((joltage_level - how_many_presses, new_buttons_changing_this_light))
            new_joltage_levels[button_impact_joltage] = joltage_level - how_many_presses
        else:
            button_wiring_with_joltage_minus_button_pressed.append((joltage_level, buttons_in_this_joltage_level)) 
    return sorted(button_wiring_with_joltage_minus_button_pressed)[::-1], new_joltage_levels

# i can make another function which will return only new wiring and joltage levels
def change_wiring_when_button_pressed(button_wiring_shema: list[tuple[int]], joltage_levels: list[int], button_pressed:tuple[int], how_many_presses:int):
    button_wiring_shema_in_dict = get_buttons_dictionary_by_lights(button_wiring_shema)
    button_wiring_with_joltage_minus_button_pressed = []
    new_joltage_levels = joltage_levels
    new_button_wiring_shema = set()
    for button_impact_joltage, buttons_in_this_joltage_level in button_wiring_shema_in_dict.items():
        joltage_level = joltage_levels[button_impact_joltage]
        if button_pressed in buttons_in_this_joltage_level:
            new_buttons_changing_this_light = buttons_in_this_joltage_level - {button_pressed}
            button_wiring_with_joltage_minus_button_pressed.append((joltage_level - how_many_presses, new_buttons_changing_this_light))
            new_joltage_levels[button_impact_joltage] = joltage_level - how_many_presses
        else:
            button_wiring_with_joltage_minus_button_pressed.append((joltage_level, buttons_in_this_joltage_level))
        new_button_wiring_shema = new_button_wiring_shema | buttons_in_this_joltage_level
    new_button_wiring_shema.remove(button_pressed)
    print(sorted(button_wiring_with_joltage_minus_button_pressed)[::-1])
    return list(new_button_wiring_shema), new_joltage_levels


print(change_wiring_when_button_pressed([(3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)], [3, 5, 4, 7], (1,3), 3))
print(change_wiring_when_button_pressed([(2, 3), (0, 1), (0, 2), (3,), (2,)], [3, 2, 4, 4], (2, 3), 3))
print("this one has empty set", change_wiring_when_button_pressed([(0, 1), (0, 2), (2,), (3,)], [3, 2, 1, 1], (0, 1), 2))
print(change_wiring_when_button_pressed([(0, 2), (2,), (3,)], [1, 0, 1, 1], (0, 2), 1))
print(change_wiring_when_button_pressed([(2,), (3,)], [0, 0, 0, 1], (3,), 1))

print('----------- recursive approach ------------')



def change_wiring_when_button_pressed(button_wiring_shema: list[tuple[int]], joltage_levels: list[int], impact_index, button_pressed ):
        
    button_wiring_shema_in_dict = get_buttons_dictionary_by_lights(button_wiring_shema)
    how_many_presses = int(impact_index / len(button_pressed))
    button_wiring_with_joltage_minus_button_pressed = []
    new_joltage_levels = [None] * len(joltage_levels)
    new_button_wiring_shema = set()
    for button_impact_joltage, buttons_in_this_joltage_level in button_wiring_shema_in_dict.items():
        # problems if i have empty set or 0 impact - do not count them
        # if button_impact_joltage <= 0 or len(buttons_in_this_joltage_level) == 0:
        #     continue

        joltage_level = joltage_levels[button_impact_joltage]
        if button_pressed in buttons_in_this_joltage_level:
            new_buttons_changing_this_light = buttons_in_this_joltage_level - {button_pressed}
            button_wiring_with_joltage_minus_button_pressed.append((joltage_level - how_many_presses, new_buttons_changing_this_light))
            new_joltage_levels[button_impact_joltage] = joltage_level - how_many_presses
        else:
            button_wiring_with_joltage_minus_button_pressed.append((joltage_level, buttons_in_this_joltage_level))
            new_joltage_levels[button_impact_joltage] = joltage_level
        new_button_wiring_shema = new_button_wiring_shema | buttons_in_this_joltage_level
    new_button_wiring_shema.remove(button_pressed)
    # print(sorted(button_wiring_with_joltage_minus_button_pressed)[::-1])
    # in case where is nothing to add to other joltage (empty set) just return all 0 in list
    print(new_joltage_levels)
    if all(level is None or level >= 0  for level in new_joltage_levels):
        return list(new_button_wiring_shema), new_joltage_levels
    return False
print(change_wiring_when_button_pressed([(3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)], [3, 5, 4, 7], 10, (1, 3) ))

print(calculate_each_button_impact([(3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)], [3, 5, 4, 7]))
def iterate_over_all_impact_buttons(button_wiring_shema: list[tuple[int]], joltage_levels: list[int], n=0, count_n = []):
    # optimization if  n == max(joltage_levels) stop and return n (problems with none values)
    if all(joltage_level == 0 for joltage_level in joltage_levels):
        # we found winner
        return n
    for impact_index, button_pressed in calculate_each_button_impact(button_wiring_shema, joltage_levels):
        new_wiring_state = change_wiring_when_button_pressed(button_wiring_shema, joltage_levels, impact_index, button_pressed)
        if new_wiring_state:
            # print(new_wiring_state)
            new_button_wiring_state, new_joltage_levels_state = new_wiring_state
            # print(n)
            count_n.append(iterate_over_all_impact_buttons(new_button_wiring_state, new_joltage_levels_state, n + int(impact_index / len(button_pressed))))
    return min(count_n)
print("final")
print(iterate_over_all_impact_buttons([(3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)], [3, 5, 4, 7])) # return 10
print(iterate_over_all_impact_buttons([(0, 2, 3, 4), (2, 3), (0, 4), (0, 1, 2), (1, 2, 3, 4)], [7, 5, 12, 7, 2])) # i should get 12
print(iterate_over_all_impact_buttons([(0, 1, 2, 3, 4), (0, 3, 4), (0, 1, 2, 4, 5), (1, 2)], [10, 11, 11, 5, 10, 5])) # should return 11
print("!!!FINISH another approach!!!")

# ---- part two from main_5.py file where i try to optimize brute force... but it was not enough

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
def get_buttons_dictionary_by_lights(button_wiring_shema: tuple):
    dict_of_buttons_by_lights = defaultdict(set)
    for button in button_wiring_shema:
        for light in button:
            dict_of_buttons_by_lights[light].add(button)
    return dict_of_buttons_by_lights


print(get_buttons_dictionary_by_lights(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1))))


# is it possible to finish from this joltage and reach 0 joltage level on each light
def joltage_reachable(max_pressed_buttons: list, joltage_levels: tuple):
    light_pressed = defaultdict(int)
    for button_pressed, button in max_pressed_buttons:
        for light in button:
            light_pressed[light] += button_pressed
    for i in range(len(joltage_levels)):
        # if a combination of all maxed pressed light is lower than joltage this is not valid joltage (can't finish from here)
        if light_pressed[i] < joltage_levels[i]:
            return False
    return True


print("joltage_reachable", joltage_reachable(
    [(22, (0, 1, 2, 3, 6)), (31, (1, 3)), (23, (2, 3)), (22, (0, 1, 2, 5, 6, 7)), (31, (4, 6, 7)), (22, (0, 1, 3, 4, 6, 7)),
     (31, (1, 3, 7)), (29, (3, 4, 5)), (29, (3, 5)), (31, (1,))], (22, 31, 23, 55, 31, 29, 35, 36)))


def valid_joltage(button_wiring_shema: tuple, joltage_levels: tuple):
    buttons_impact_light = get_buttons_dictionary_by_lights(button_wiring_shema)
    for i, joltage_level in enumerate(joltage_levels):
        # check which button can press first light (and then next)
        set_of_buttons_that_affect_this_joltage_level = buttons_impact_light[i]
        max_presses_possible_for_this_joltage_level_light = 0
        for button in set_of_buttons_that_affect_this_joltage_level:
            # iterate over this set of buttons that effect this light
            # if all of buttons from set can't press joltage level required for this light than we failed
            # check for each button how many times can possible be pressed for this joltage level require
            if button == (i,):
                # case where this button can be pressed as many times as you want - no limitations from effecting other lights 
                max_presses_possible_for_this_joltage_level_light += joltage_level
            else:
                max_presses_possible_for_this_joltage_level_light += min(joltage_levels[light] for light in button if light != i)
        if max_presses_possible_for_this_joltage_level_light < joltage_level:
            return False
        max_presses_possible_for_this_joltage_level_light = 0
    return True


print('valid_joltage', valid_joltage(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), (8, 0, 1, 1)))
print('valid_joltage', valid_joltage(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), (3, 0, 4, 2)))


def get_max_presses_for_button(button_wiring_shema: tuple, joltage_levels: tuple):
    buttons_max_presses = defaultdict(list)
    buttons_by_lights = get_buttons_dictionary_by_lights(button_wiring_shema)
    for light, buttons_set in buttons_by_lights.items():
        for button in buttons_set:
            buttons_max_presses[button].append(joltage_levels[light])
    # return only minimum from each list for each button
    return {button: min(max_button_impact) for button, max_button_impact in buttons_max_presses.items()}


print('get_max_presses_for_button', get_max_presses_for_button(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), (3, 5, 4, 7)))


# print('get_max_presses_for_button', get_max_presses_for_button(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), (8, 0, 1, 1)))

# calculate minimum presses that button needs in this wiring shema and joltage
def get_min_presses_for_button(button_wiring_shema: tuple, joltage_levels: tuple):
    buttons_max_presses = get_max_presses_for_button(button_wiring_shema, joltage_levels)
    buttons_by_lights = get_buttons_dictionary_by_lights(button_wiring_shema)
    buttons_min_presses = defaultdict(int)
    for light, buttons_set in buttons_by_lights.items():
        for button in buttons_set:
            joltage_for_this_set_of_buttons = joltage_levels[light]
            for rest_button in buttons_set:
                # subtract max presses for each rest button from joltage of light
                if rest_button != button:
                    joltage_for_this_set_of_buttons -= buttons_max_presses[rest_button]
            if joltage_for_this_set_of_buttons <= 0:
                # i think i can go from 1 because index can start with 1... 0 presses makes no sense
                joltage_for_this_set_of_buttons = 1  # it works with 1 (0 not needed)
            buttons_min_presses[button] = joltage_for_this_set_of_buttons
    return buttons_min_presses


print('get_min_presses_for_button', get_min_presses_for_button(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), (3, 5, 4, 7)))
print('get_min_presses_for_button',
      get_min_presses_for_button(((0, 1, 2, 3, 4), (0, 3, 4), (0, 1, 2, 4, 5), (1, 2)), (10, 11, 11, 5, 10, 5)))


# print('get_min_presses_for_button', get_min_presses_for_button(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), (8, 0, 1, 1)))


# implement function which will return for each button the len for min buttons that inpacty this button min len from each light
# i want to have more impact if one buttin has only one or two buttons impact one number (if it is one it must start with this one!!
def count_wiring_diagram_to_lights(button_wiring_shema: tuple):
    return Counter(light for button in button_wiring_shema for light in button)


print("count_wiring_diagram_to_lights", count_wiring_diagram_to_lights(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1))
                                                                       ))


def get_min_lights_from_button(button: tuple, button_wiring_shema: tuple):
    get_pressed_light_in_all_wiring_button_diagram = count_wiring_diagram_to_lights(button_wiring_shema)
    return min(get_pressed_light_in_all_wiring_button_diagram[light] for light in button)


print("get_min_lights_from_button", get_min_lights_from_button((0, 2), ((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1))))


# returns index out of range if there is no more buttons
def get_buttons_impacting_minimum_lights(button_wiring_shema: tuple):
    button_wiring_shema_in_dict = get_buttons_dictionary_by_lights(button_wiring_shema)
    # sort values form button wiring in dict and sort it by len of set
    return sorted([value for key, value in button_wiring_shema_in_dict.items()], key=len)[0]


print("get_buttons_impacting_minimum_lights", get_buttons_impacting_minimum_lights(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1))))


# todo: implement press of two buttons together

# implement main logic script for getting impact list sorted by biggest options for valid presses in one cycle
# calculate impact from len(button) and number of presses to this button

# i will need to calculate the impact of each button (how many times can be pressed * how many lights each button turn on len(button))
# i should take only the smallest number from one button (like one button effect multiple lights in joltage levels - take joltage levels minimal number)
# this function return list of all buttons which has biggest impact first
#

# possible optimization to calculate impact only for one group of buttons which impact only one (most important) light
# this will shorter the list of all impacts...
def calculate_each_button_impact(button_wiring_shema: tuple, joltage_levels: tuple) -> list[
                                                                                           tuple[int, tuple[int]]] | bool:
    # button_wiring_shema_in_dict = get_buttons_dictionary_by_lights(button_wiring_shema)
    buttons_with_impact_numbers = []
    buttons_max_pressed = []
    buttons_min_presses_dict = get_min_presses_for_button(button_wiring_shema, joltage_levels)
    for button in button_wiring_shema:
        min_light_joltage = math.inf
        for light in button:
            calculate_joltage_for_particular_light = joltage_levels[light]
            if calculate_joltage_for_particular_light < min_light_joltage:
                min_light_joltage = calculate_joltage_for_particular_light
        # you get how many presses can possible this button do from joltage levels (if joltage level for (0,) is 5 and this is smallest joltage than return this min
        # iterate from this min for each button that you get all possible joltage levels
        buttons_max_pressed.append((min_light_joltage, button))

        # get min pressed for each button
        button_min_presses = buttons_min_presses_dict[button]

        min_lights_in_button_from_button_wiring_shema = get_min_lights_from_button(button, button_wiring_shema)
        # can add impact to if there is less buttons possible for one number than we should process this one first
        for each_joltage_level in range(button_min_presses, min_light_joltage + 1):
            # i just decided to take len(button) * len(button) for len to have bigger impact - it is important that buttons that effect multiple lights to try first
            # this is just my practical decision - it may be bugged?
            buttons_with_impact_numbers.append(
                (each_joltage_level * (len(button) ** 2) * (10 ** 2 - min_lights_in_button_from_button_wiring_shema ** 2),
                 button))

    # if you can't press as many times as joltage on each light from all buttons together than this is not valid joltage
    # if there is no candidate - dead end
    if not buttons_with_impact_numbers or not joltage_reachable(buttons_max_pressed, joltage_levels):
        # print(f"can't complete from this joltage: {joltage_levels}")
        return False
    else:
        # i return sorted impact (from this you can calculate button pressed (impact / len(button) ** 2) and actual button
        return sorted(buttons_with_impact_numbers)[::-1]


print('calculate_each_button_impact', calculate_each_button_impact(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((3, 5, 4, 7))))
print('calculate_each_button_impact',
      calculate_each_button_impact(((0, 1, 2, 3, 4), (0, 3, 4), (0, 1, 2, 4, 5), (1, 2)), (10, 11, 11, 5, 10, 5)))
print('calculate_each_button_impact', calculate_each_button_impact(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((8, 0, 1, 1))))


# i do not use this because it do not pass tests
def calculate_biggest_joltage_button_impact(button_wiring_shema: tuple, joltage_levels: tuple) -> list[
                                                                                                      tuple[int, tuple[
                                                                                                          int]]] | bool:
    # find buttons that affect light with biggest joltage - list of all indexes
    max_joltage_indexes = [max_index for max_index in joltage_levels if max_index == max(joltage_levels)]
    buttons_by_lights = get_buttons_dictionary_by_lights(button_wiring_shema)
    sets_of_all_buttons_affect_max_light = set()
    for one_joltage_max_index in max_joltage_indexes:
        for i, joltage_level in enumerate(joltage_levels):
            if joltage_level == one_joltage_max_index:
                for button in buttons_by_lights[i]:
                    sets_of_all_buttons_affect_max_light.add(button)

    buttons_with_impact_numbers = []
    buttons_max_pressed = []
    buttons_min_presses_dict = get_min_presses_for_button(button_wiring_shema, joltage_levels)
    # buttons_to_calculate_impact = get_buttons_impacting_minimum_lights(button_wiring_shema)
    for button in button_wiring_shema:
        if button in sets_of_all_buttons_affect_max_light:
            min_light_joltage = math.inf
            for light in button:
                calculate_joltage_for_particular_light = joltage_levels[light]
                if calculate_joltage_for_particular_light < min_light_joltage:
                    min_light_joltage = calculate_joltage_for_particular_light
            # you get how many presses can possible this button do from joltage levels (if joltage level for (0,) is 5 and this is smallest joltage than return this min
            # iterate from this min for each button that you get all possible joltage levels
            buttons_max_pressed.append((min_light_joltage, button))

            # get min pressed for each button
            button_min_presses = buttons_min_presses_dict[button]

            min_lights_in_button_from_button_wiring_shema = get_min_lights_from_button(button, button_wiring_shema)
            # can add impact to if there is less buttons possible for one number than we should process this one first
            for each_joltage_level in range(button_min_presses, min_light_joltage + 1):
                # i just decided to take len(button) * len(button) for len to have bigger impact - it is important that buttons that effect multiple lights to try first
                # this is just my practical decision - it may be bugged?
                buttons_with_impact_numbers.append(
                    (each_joltage_level * (len(button) ** 2) * (10 ** 2 - min_lights_in_button_from_button_wiring_shema ** 2),
                     button))

    # if you can't press as many times as joltage on each light from all buttons together than this is not valid joltage
    # if there is no candidate - dead end
    # if not buttons_with_impact_numbers or not joltage_reachable(buttons_max_pressed, joltage_levels):
    #     # print(f"can't complete from this joltage: {joltage_levels}")
    #     return False
    # else:
    # i return sorted impact (from this you can calculate button pressed (impact / len(button) ** 2) and actual button
    return sorted(buttons_with_impact_numbers)[::-1]


print('calculate_biggest_joltage_button_impact',
      calculate_biggest_joltage_button_impact(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((3, 5, 4, 7))))
print('calculate_biggest_joltage_button_impact',
      calculate_biggest_joltage_button_impact(((0, 1, 2, 3, 4), (0, 3, 4), (0, 1, 2, 4, 5), (1, 2)), (10, 11, 11, 5, 10, 5)))
print('calculate_biggest_joltage_button_impact',
      calculate_biggest_joltage_button_impact(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((8, 0, 1, 1))))


def calculate_new_joltage_levels(button: tuple, press_button_n_times: int, joltage_levels: tuple):
    new_joltage_levels = []
    for joltage_index, joltage_level in enumerate(joltage_levels):
        if joltage_index in button:
            new_joltage_levels.append(joltage_level - press_button_n_times)
        else:
            new_joltage_levels.append(joltage_level)
    return new_joltage_levels


def get_all_valid_joltage_children(button_wiring_shema: tuple, joltage_levels_with_n: tuple[tuple, int]):
    new_joltage_with_button_pressed = []
    joltage_levels, n = joltage_levels_with_n
    # first get list of sorted impact buttons on current button_wiring_shema and current joltage_levels
    buttons_with_presses_impact_list = calculate_each_button_impact(button_wiring_shema, joltage_levels)
    if buttons_with_presses_impact_list:
        for impact_number, button in buttons_with_presses_impact_list:
            min_lights_in_button_from_button_wiring_shema = get_min_lights_from_button(button, button_wiring_shema)
            press_button_n_times = impact_number // (
                        (len(button) ** 2) * (10 ** 2 - min_lights_in_button_from_button_wiring_shema ** 2))
            # calculate new joltage levels
            # need to subtract from joltage based on impact list
            new_joltage_levels = calculate_new_joltage_levels(button, press_button_n_times, joltage_levels)

            # if we have exactly two buttons which affect this light (two buttons in 

            # check if it is possible to finish in (0,0,0,0)
            if valid_joltage(button_wiring_shema, tuple(new_joltage_levels)):
                new_joltage_with_button_pressed.append((tuple(new_joltage_levels), press_button_n_times + n, button))
    return new_joltage_with_button_pressed


def button_one_and_button_two_impact_one_light(button_wiring_shema: tuple, joltage_levels_with_n: tuple[tuple, int]):
    joltage_levels, n = joltage_levels_with_n
    buttons_impact_light = get_buttons_dictionary_by_lights(button_wiring_shema)
    for light, set_of_buttons_effect_this_light in buttons_impact_light.items():
        if len(set_of_buttons_effect_this_light) == 2:
            # exactly two buttons which affect one light
            button1 = set_of_buttons_effect_this_light.pop()
            button2 = set_of_buttons_effect_this_light.pop()
            max_presses_for_button1_and_button2_together = joltage_levels[light]
            get_all_valid_joltage_children(button_wiring_shema, joltage_levels_with_n)
            # now we have button one and button two... and how many presses is max for both


def calculate_next_step(button_wiring_shema: tuple, joltage_levels_with_n: tuple[tuple, int]):
    joltage_level_with_all_children = {}
    joltage_levels, n = joltage_levels_with_n

    # if one light has only one possible button to press than press only this button max times first
    buttons_impact_light = get_buttons_dictionary_by_lights(button_wiring_shema)
    for light, set_of_buttons_effect_this_light in buttons_impact_light.items():
        # i want to check first this case where we know exactly what we need to do
        if len(set_of_buttons_effect_this_light) == 1:
            # case where we have only one buttons effect this light
            button = set_of_buttons_effect_this_light.pop()
            press_button_n_times = joltage_levels[light]
            new_joltage_levels = calculate_new_joltage_levels(button, press_button_n_times, joltage_levels)

            joltage_level_with_all_children[joltage_levels_with_n] = [
                (tuple(new_joltage_levels), n + press_button_n_times, button)]
            # optimization for only one possible button pressed in this step
            return joltage_level_with_all_children

        # optimization if you have only two buttons which effect single light you can calculate how many times less you will press first button - second button 
        # elif len(set_of_buttons_effect_this_light) == 2:
        #     button1 = set_of_buttons_effect_this_light.pop()
        #     button2 = set_of_buttons_effect_this_light.pop()
        #     press_button1_n_times = joltage_levels[light]
    new_joltage_with_buttons_pressed = get_all_valid_joltage_children(button_wiring_shema, joltage_levels_with_n)
    joltage_level_with_all_children[(tuple(joltage_levels), n)] = new_joltage_with_buttons_pressed
    return joltage_level_with_all_children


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


# 
# def all_paths(button_wiring_shema: list[tuple[int]], joltage_levels_with_n: tuple[tuple, int], all_joltage = [], visited=set()):
#     # if joltage_levels_with_n in visited:
#     #     return all_joltage
#     if joltage_levels_with_n[0] == (0,) * len(joltage_levels_with_n[0]):
#         # print(all_joltage)
#         return all_joltage
#     list_of_all_children = calculate_next_step(button_wiring_shema, joltage_levels_with_n)
#     if not list_of_all_children:
#         return all_joltage
#     else:
#         for children in list_of_all_children[joltage_levels_with_n]:
#             visited.add(children)
#             all_joltage.extend(children)
#             all_paths(button_wiring_shema, children)
#             
#             

# print(all_paths([(3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)], ((3, 5, 4, 7), 0)))
# 
# def simple_recursion(button_wiring_shema: list[tuple[int]], joltage_levels_with_n: tuple[tuple, int],lst=None, visited=None):
#     if lst is None:
#         lst = []
#     if visited is None:
#         visited = set()
#     print(joltage_levels_with_n)
#     if joltage_levels_with_n[0] == (0,) * len(joltage_levels_with_n[0]):
#         lst.append(joltage_levels_with_n[1])
#         return joltage_levels_with_n[1]
#     elif len(lst) == 10:
#         return lst
#     else:
#         if joltage_levels_with_n not in visited:
#             visited.add(joltage_levels_with_n)
#             for j in calculate_next_step(button_wiring_shema, joltage_levels_with_n)[joltage_levels_with_n]:
#                 result = (simple_recursion(button_wiring_shema, j, lst, visited))
#                 if result is not None:
#                     return result
#         return None

@lru_cache(maxsize=None)
def simple_recursion(button_wiring_shema: tuple, joltage_levels_with_n: tuple[tuple, int]):
    # print(joltage_levels_with_n)
    # Base case: reached zero state
    if joltage_levels_with_n[0] == (0,) * len(joltage_levels_with_n[0]):
        return joltage_levels_with_n[1]

    # Recursive case
    next_steps = calculate_next_step(button_wiring_shema, joltage_levels_with_n)
    # check only top 10 most impact buttons each iteration
    if next_steps:

        for j in next_steps[joltage_levels_with_n]:  # [:30]:
            new_joltage, n, button = j
            new_button_wiring_shema = tuple(wiring_button for wiring_button in button_wiring_shema if wiring_button != button)
            result = simple_recursion(new_button_wiring_shema, tuple((new_joltage, n)))
            if result is not None:  # Fixed: handles 0 correctly
                return result  # Fixed: return actual result

    return None  # Explicitly return None if no path found


print("simple_recursion first small", simple_recursion(((3,), (1, 3), (2,), (2, 3), (0, 2), (0, 1)), ((3, 5, 4, 7), 0)))
print(simple_recursion(((0, 1), (2, 3), (1,), (1, 2, 3)), ((12, 15, 12, 12), 0)))
print(simple_recursion(((0, 1), (2, 3), (0, 2, 3)), ((40, 20, 23, 23), 0)))
print('main problem', simple_recursion(((1, 2, 4), (3,), (4,), (0, 3, 4), (2, 4)), ((12, 5, 147, 24, 171), 0)))
# print(simple_recursion(((3, 4, 5), (0, 2, 4), (0, 2, 3, 4), (0, 1, 3, 4), (0, 4, 5), (4,), (1, 2, 4, 5), (0, 1, 2, 4)), ((31, 23, 12, 29, 47, 12), 0)))
# print(simple_recursion(((0, 2, 3), (2,), (1, 2, 4)), ((14, 20, 52, 14, 20), 0)))
print()
print(calculate_next_step(((2, 3), (1,), (1, 2, 3)), ((0, 3, 12, 12), 12)))
# i get None for this bigger set - joltage
print(calculate_next_step(
    ((0, 1, 2, 3, 6), (1, 3), (2, 3), (0, 1, 2, 5, 6, 7), (4, 6, 7), (0, 1, 3, 4, 6, 7), (1, 3, 7), (3, 4, 5), (3, 5), (1,)),
    ((22, 31, 23, 55, 31, 29, 35, 36), 0)))


# print(simple_recursion(((0, 1, 2, 3, 6), (1, 3), (2, 3), (0, 1, 2, 5, 6, 7), (4, 6, 7), (0, 1, 3, 4, 6, 7), (1, 3, 7), (3, 4, 5), (3, 5), (1,)), ((22, 31, 23, 55, 31, 29, 35, 36), 0)))
# print(simple_recursion(((2, 4, 9), (0, 2, 3, 4, 5, 6, 7, 8), (0, 1, 3), (2, 3, 7, 8), (0, 1, 2, 6, 8), (4, 5), (0, 3, 5, 6, 9), (1, 5, 7, 8), (1, 2, 3, 4, 8), (0, 1, 2, 4, 5, 6, 9), (0, 1, 2, 3, 4, 6, 9)), ((239, 247, 254, 255, 237, 25, 219, 21, 34, 228), 0)))

# print("simple_recursion did not complete in whole night: ", simple_recursion(((0, 1, 3, 4, 5, 7), (1, 2, 3, 4, 6, 8, 9), (0, 1, 3, 4, 5, 9), (5, 8), (3, 4, 5), (0, 2, 5, 6, 8), (0, 2, 3, 4, 9), (0, 2, 4, 6, 7, 9), (0, 1, 2, 3, 5, 7, 9)), ((90, 48, 77, 72, 72, 70, 40, 58, 32, 65), 0)))

# this one return none
# print("simple_recursion returns"
#       " none: ", simple_recursion(((1, 2, 6), (0,), (1, 2, 3, 4, 6, 7), (1, 5, 7), (1, 3, 6, 7), (0, 1, 2, 3, 4, 5), (0, 2, 3, 7), (1, 3, 5, 6, 7), (2, 4, 5, 6)), ((43, 57, 67, 48, 38, 58, 43, 55), 0)))

# print(simple_recursion(((2,3,4,6), (2,5), (1,3,4,5,6), (1,2,5,6), (0,5,6), (0,1,2,3,4,6), (1,2,3,5,6), (1,3,4,6), (0,2,3,4,5,6)), ((23,42,62,53,35,62,74), 0)))

# not the right way!
def max_joltage_has_all_lights(button_wiring: tuple, joltage_levels: tuple):
    max_joltage_index = joltage_levels.index(max(joltage_levels))
    buttons_by_lights = get_buttons_dictionary_by_lights(button_wiring)
    set_of_all_buttons_affect_max_light = buttons_by_lights[max_joltage_index]
    union_of_all_max_index_buttons = set()
    for button in set_of_all_buttons_affect_max_light:
        for light in button:
            union_of_all_max_index_buttons.add(light)
    if len(union_of_all_max_index_buttons) == len(joltage_levels):
        return True
    return False


print("max_joltage_has_all_lights", max_joltage_has_all_lights(
    ((2, 4, 9), (0, 2, 3, 4, 5, 6, 7, 8), (0, 1, 3), (2, 3, 7, 8), (0, 1, 2, 6, 8), (4, 5), (0, 3, 5, 6, 9), (1, 5, 7, 8),
     (1, 2, 3, 4, 8), (0, 1, 2, 4, 5, 6, 9), (0, 1, 2, 3, 4, 6, 9)), (239, 247, 254, 255, 237, 25, 219, 21, 34, 228)))

# !!! this should return false:
print(max_joltage_has_all_lights(((1, 2, 4), (3,), (4,), (0, 3, 4), (2, 4)), (12, 5, 147, 24, 171)))  # the right number is 183!


# it seams that i need to remove each lights joltage value from sum of all joltage - example : sum((3,5,4,7)) - 5 - 4
# in other words you need to sum only the one you need... sometimes max only sometimes you take two different numbers

# this solution will only include sum of joltage but i need to figure out logic behind


# try with function which checks if max value si the right - and use only numbers from max... if it is not add min number...
# i do not know if this will work
def part_2(file_name):
    count_button_presses = 0
    list_of_n = []
    for light_diagram, button_wiring, joltage_requirements in read_lines(file_name):
        print(f"we are at joltage: {joltage_requirements} current count in {count_button_presses}")
        # here you add from main recursive function for each line...
        get_min_presses_for_each_line = simple_recursion(button_wiring, (joltage_requirements, 0))
        if get_min_presses_for_each_line:
            count_button_presses += get_min_presses_for_each_line
            list_of_n.append(get_min_presses_for_each_line)
        else:
            print((button_wiring, joltage_requirements))
    return count_button_presses


print(part_2(s))

print(part_2(s))
def test_part_1():
    assert part_1(s) == 7
    assert part_1(l) == 390


def test_part_2():
    assert part_2(s) == 33


if __name__ == "__main__":
    small_input = read_lines(s)
    large_input = read_lines(l)
    print(small_input)
    print(large_input)
    print("First part: ", part_1(l))
    # print("Second part: ", part_2(l))

# part 2 too low:
# 12482
# 12493
# 12552

# part 2 too high:
# 15552




