with open('./A2_ChoreoGraph/choreo01.txt', 'r') as file:
    content = file.readlines()
new_cont = []
for element in content:
    new_cont.append(element.replace('\n', ''))
content = new_cont

TOTAL_LENGTH = content[0]
content.pop(0)

TOTAL_DANCES = content[0]
content.pop(0)

DANCES = []

for dance in content:
    dance = dance.split(' ')
    DANCES.append(dance)

mue = 0

value_pairs = []
while True:
    ep = 16 - 2 * mue
    if ep < 0:
        break
    value_pairs.append([mue, ep])
    mue += 1


print(value_pairs)

print(DANCES)