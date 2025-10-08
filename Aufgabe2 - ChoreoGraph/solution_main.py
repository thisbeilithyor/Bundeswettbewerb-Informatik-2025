import itertools
import more_itertools
from Dance import Dance

INITIAL_STATE = "ABCDEFGHIJKLMNOP"

with open('./choreo04.txt', 'r') as file:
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


print("Es gibt", len(legit_action_cascades), "Lösungen")
for solution in legit_action_cascades:
    print(solution)
