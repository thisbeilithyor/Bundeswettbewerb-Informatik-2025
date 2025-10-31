import itertools
import more_itertools
from Dance import Dance
import sys

INITIAL_STATE = "ABCDEFGHIJKLMNOP"

def load_choreo_from_txtfile(filepath):

    with open(filepath, 'r') as file:
        content = file.readlines()

    a = []
    for line in content:
        line = line.replace('\n', '')
        a.append(line)
    content = a

    TOTAL_BARS_LENGTH = int(content[0])
    content.pop(0)

    NUMBER_OF_DANCES = int(content[0])
    content.pop(0)

    DANCES = []

    for dance in content:
        dance = dance.split(' ')
        new_dance = Dance(dance[0], int(dance[1]), dance[2], INITIAL_STATE=INITIAL_STATE)
        DANCES.append(new_dance)

    return TOTAL_BARS_LENGTH, NUMBER_OF_DANCES, DANCES

def calculate_maxMultipliers(DANCES):
    
    for dance in DANCES:
        length = dance.length
        maxMultiplier = int(TOTAL_BARS_LENGTH / length)
        dance.set_maxMultiplier(maxMultiplier)

def get_valid_combinations(DANCES):

    ranges = [range(dance.maxMultiplier + 1) for dance in DANCES]
    valid_combinations = []

    for multipliers in itertools.product(*ranges):
        total = sum(m * d.length for m, d in zip(multipliers, DANCES))
        if total == TOTAL_BARS_LENGTH:
            valid_combinations.append(multipliers)
    
    print(valid_combinations)
    return valid_combinations

def indices_to_dancenames(indices):
    dancenames = ""
    for index in indices:
        dancenames += str(DANCES[int(index)].name) + " -> "
    dancenames = dancenames[:-3]
    return dancenames

def get_legit_action_cascades(valid_combinations):
    legit_action_cascades = []
    for counter, combination in enumerate(valid_combinations):
        dance_indices = []
        for index, element in enumerate(combination):
            for _ in range(element):
                dance_indices.append(index)

        all_action_cascades = list(more_itertools.distinct_permutations(dance_indices))
        for action_cascade in all_action_cascades:
            currentState = INITIAL_STATE
            for dance_index in action_cascade:
                currentState = DANCES[dance_index].exec_pattern(currentState)
            if currentState == INITIAL_STATE:
                legit_action_cascades.append(action_cascade)
    return legit_action_cascades

def calculate_five_best_solutions(legit_action_cascades, DANCES):
    # möglichst viele unterschiedliche Figuren werden eingebaut:
    # wenn mehrere in dieser Kategorie "gleich gut" sind, wird die erstebeste als Lösung ausgegeben
    current_highest_number_of_different_figures = 0
    SOLUTION_1 = legit_action_cascades[0]
    for solution in legit_action_cascades:
        unique_figures = set(solution)
        number_of_unique_figures = len(unique_figures)
        if number_of_unique_figures > current_highest_number_of_different_figures:
            current_highest_number_of_different_figures = number_of_unique_figures
            SOLUTION_1 = solution

    
    # möglichst viele Figuren werden eingebaut
    current_highest_number_of_figures = 0
    SOLUTION_2 = legit_action_cascades[0]
    for solution in legit_action_cascades:
        length = len(solution)
        if length > current_highest_number_of_figures:
            current_highest_number_of_figures = length
            SOLUTION_2 = solution
    
    # möglichst wenige Figuren werden eingebaut
    current_lowest_number_of_figures = len(legit_action_cascades[0])
    SOLUTION_3 = legit_action_cascades[0]
    for solution in legit_action_cascades:
        length = len(solution)
        if length < current_lowest_number_of_figures:
            current_lowest_number_of_figures = length
            SOLUTION_3 = solution

    # strecke insgesamt möglichst groß:
    highest_movement_sum = 0
    SOLUTION_4 = legit_action_cascades[0]
    for solution in legit_action_cascades:
        dance_movement_sum = 0
        for dance_index in solution:
            dance_movement_sum += DANCES[int(dance_index)].movement_distance
        if dance_movement_sum > highest_movement_sum:
            highest_movement_sum = dance_movement_sum
            SOLUTION_4 = solution
    
    # strecke insgesamt möglichst klein
    lowest_movement_sum = highest_movement_sum
    SOLUTION_5 = SOLUTION_4
    for solution in legit_action_cascades:
        dance_movement_sum = 0
        for dance_index in solution:
            dance_movement_sum += DANCES[int(dance_index)].movement_distance
        if dance_movement_sum < lowest_movement_sum:
            lowest_movement_sum = dance_movement_sum
            SOLUTION_5 = solution

    return SOLUTION_1, SOLUTION_2, SOLUTION_3, SOLUTION_4, SOLUTION_5

def print_solutions(legit_action_cascades, DANCES):
    if len(legit_action_cascades) == 0:
        print("Es gibt keine mögliche Choreographie")
    elif len(legit_action_cascades) == 1:
        print("Es gibt eine einzige Lösung: ", legit_action_cascades[0])
    else:
        SOLUTION_1, SOLUTION_2, SOLUTION_3, SOLUTION_4, SOLUTION_5 = calculate_five_best_solutions(legit_action_cascades, DANCES)
        
        print("(1) Möglichst viele unterschiedliche Figuren werden eingebaut:", indices_to_dancenames(SOLUTION_1))
        print("(2) Möglichst viele Figuren werden eingebaut:", indices_to_dancenames(SOLUTION_2))
        print("(3) Möglichst wenige Figuren werden eingebaut:", indices_to_dancenames(SOLUTION_3))
        print("(4) Die von allen Tanzenden insgesamt zurückgelegte Strecke soll möglichst groß sein:", indices_to_dancenames(SOLUTION_4))
        print("(5) Die von allen Tanzenden insgesamt zurückgelegte Strecke soll möglichst klein sein:", indices_to_dancenames(SOLUTION_5))
        
        # => Was wenn alle Ergebnisse die gleichen Eigenschaften besitzen ? -> E-Mail; zählt das als eine Lösung ?

filepath = sys.argv[1]
TOTAL_BARS_LENGTH, NUMBER_OF_DANCES, DANCES = load_choreo_from_txtfile(filepath=filepath)

calculate_maxMultipliers(DANCES=DANCES)

#length
valid_combinations = get_valid_combinations(DANCES=DANCES)

#order -> so that INITIAL_STATE = ENDSTATE
legit_action_cascades = get_legit_action_cascades(valid_combinations=valid_combinations)

print_solutions(legit_action_cascades, DANCES=DANCES)
