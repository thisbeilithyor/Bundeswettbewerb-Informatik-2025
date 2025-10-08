import itertools
import more_itertools
from Dance import Dance

INITIAL_STATE = "ABCDEFGHIJKLMNOP"

with open('./A2_ChoreoGraph/choreo06.txt', 'r') as file:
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

#calculate maxMultipliers
for dance in DANCES:
    length = dance.length
    maxMultiplier = int(TOTAL_BARS_LENGTH / length)
    dance.set_maxMultiplier(maxMultiplier)

ranges = [range(dance.maxMultiplier + 1) for dance in DANCES]
valid_combinations = []

for multipliers in itertools.product(*ranges):
    total = sum(m * d.length for m, d in zip(multipliers, DANCES))
    if total == TOTAL_BARS_LENGTH:
        valid_combinations.append(multipliers)

newState = DANCES[0].exec_pattern(INITIAL_STATE)
newState = DANCES[0].exec_pattern(newState)

legit_action_cascades = []

progress = 0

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

def indices_to_dancenames(indices):
    dancenames = ""
    for index in indices:
        dancenames += str(DANCES[int(index)].name) + " -> "
    dancenames = dancenames[:-3]
    return dancenames

if len(legit_action_cascades) == 0:
    print("Es gibt keine mögliche Choreographie")
elif len(legit_action_cascades) == 1:
    print("Es gibt eine einzige Lösung: ", legit_action_cascades[0])
else:
    # print("Es gibt", len(legit_action_cascades), "Lösungen")
    
    # möglichst viele unterschiedliche Figuren werden eingebaut:
    # wenn mehrere in dieser Kategorie "gleich gut" sind, wird die erstebeste als Lösung ausgegeben
    current_highest_number_of_different_figures = 0
    SOLUTION_1_möglichst_viele_unterschiedliche_Figuren = legit_action_cascades[0]
    for solution in legit_action_cascades:
        unique_figures = set(solution)
        number_of_unique_figures = len(unique_figures)
        if number_of_unique_figures > current_highest_number_of_different_figures:
            current_highest_number_of_different_figures = number_of_unique_figures
            SOLUTION_1_möglichst_viele_unterschiedliche_Figuren = solution

    
    # möglichst viele Figuren werden eingebaut
    current_highest_number_of_figures = 0
    SOLUTION_2_möglichst_viele_Figuren = legit_action_cascades[0]
    for solution in legit_action_cascades:
        length = len(solution)
        if length > current_highest_number_of_figures:
            current_highest_number_of_figures = length
            SOLUTION_2_möglichst_viele_Figuren = solution
    
    # möglichst wenige Figuren werden eingebaut
    current_lowest_number_of_figures = len(legit_action_cascades[0])
    SOLUTION_3_mögliche_wenige_Fiuguren = legit_action_cascades[0]
    for solution in legit_action_cascades:
        length = len(solution)
        if length < current_lowest_number_of_figures:
            current_lowest_number_of_figures = length
            SOLUTION_3_mögliche_wenige_Fiuguren = solution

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
    
    lowest_movement_sum = highest_movement_sum
    SOLUTION_5 = SOLUTION_4
    for solution in legit_action_cascades:
        dance_movement_sum = 0
        for dance_index in solution:
            dance_movement_sum += DANCES[int(dance_index)].movement_distance
        if dance_movement_sum < lowest_movement_sum:
            lowest_movement_sum = dance_movement_sum
            SOLUTION_5 = solution

    
    print("(1) Möglichst viele unterschiedliche Figuren werden eingebaut:", indices_to_dancenames(SOLUTION_1_möglichst_viele_unterschiedliche_Figuren))
    print("(2) Möglichst viele Figuren werden eingebaut:", indices_to_dancenames(SOLUTION_2_möglichst_viele_Figuren))
    print("(3) Möglichst wenige Figuren werden eingebaut:", indices_to_dancenames(SOLUTION_3_mögliche_wenige_Fiuguren))
    print("(4) Die von allen Tanzenden insgesamt zurückgelegte Strecke soll möglichst groß sein:", indices_to_dancenames(SOLUTION_4))
    print("(5) Die von allen Tanzenden insgesamt zurückgelegte Strecke soll möglichst klein sein:", indices_to_dancenames(SOLUTION_5))

    # Was wenn alle Ergebnisse die gleichen Eigenschaften besitzen ? -> E-Mail; zählt das als eine Lösung ?
