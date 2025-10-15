import matplotlib.pyplot as plt
import numpy as np
def load_file_into_lists(lines):
    path_list = []
    path_iterations = lines[0]

    iterations_counter = 0

    lake_list = []
    current_lake = []
    number_of_lakes = 0
    lake_length = 0

    current_reading = "path"

    counter = 0

    for line in lines:
        if current_reading == "path" and counter != 0:
            path_list.append(line)
            iterations_counter = iterations_counter + 1

            if iterations_counter >= int(path_iterations):
                current_reading = "number_of_lakes"
            
        elif current_reading == "number_of_lakes":
            number_of_lakes = line
            current_reading = "lake_length"

        elif current_reading == "lake_length":
            lake_length = line
            current_reading = "lake"
            iterations_counter = 0
        
        elif current_reading == "lake":
            current_lake.append(line)
            iterations_counter = iterations_counter + 1
            if iterations_counter >= int(lake_length):
                current_reading="lake_length"
                lake_list.append(current_lake)
                current_lake = []

        counter = counter + 1

    return path_list, lake_list



def transform_path_to_coordinates(orginalList):
    new_list = []
    for e in orginalList:
        e = e.rstrip('\n')
        e = [int(x) for x in e.split(' ')]
        new_list.append(e)
    return new_list
def transform_p_to_coordinates(originalList):
    new_lake_list = []
    for lake in originalList:
        new_list = []
        for e in lake:
            e = e.rstrip('\n')
            e = [int(x) for x in e.split(' ')]
            new_list.append(e)
        new_lake_list.append(new_list)
    return new_lake_list
def find_max_x_y_values(path_list, lake_list):

    max_x_path = 0
    max_y_path = 0
    for path in path_list:
        if path[0] > max_x_path:
            max_x_path = path[0]
        if path[2] > max_x_path:
            max_x_path = path[2]
        if path[1] > max_y_path:
            max_y_path = path[1]
        if path[3] > max_y_path:
            max_y_path = path[3]
    print(max_x_path)

    max_x_lake = 0
    max_y_lake = 0
    for lake in lake_list:
        for coordinate in lake:
            if coordinate[0] > max_x_lake:
                max_x_lake = coordinate[0]
            if coordinate[1] > max_y_lake:
                max_y_lake = coordinate[1]


    max_y = 0
    if max_y_lake>max_y_path:
        max_y = max_y_lake
    else:
        max_y = max_y_path

    max_x = 0
    if max_x_lake>max_x_path:
        max_x = max_x_lake
    else:
        max_x = max_x_path
    
    return max_x, max_y

with open('./A3_NasserHund/hund03.txt') as file:
    lines = file.readlines()
raw_paths, raw_lakes = load_file_into_lists(lines)
path_list = transform_path_to_coordinates(raw_paths)
lake_list = transform_p_to_coordinates(raw_lakes)
max_x, max_y = find_max_x_y_values(path_list, lake_list)

print(max_x)

for path in path_list:
    vector_x = path[2] - path[0]
    vector_y = path[3] - path[1]
    origin = [path[0]], [path[1]]        # Origin point (0,0)
    vector = [vector_x], [vector_y]        # Vector components (2,3)
    plt.quiver(*origin, *vector, angles='xy', scale_units='xy', scale=1, color='r')

for lake in lake_list:
    print(lake)
    for idx, coordinate in enumerate(lake):
        print(coordinate)
        print(idx)
        point_1 = lake[idx]
        if idx+1 >= len(lake):
            point_2 = lake[0]
        else:
            point_2 = lake[idx+1]
        origin = [point_1[0]], [point_1[1]]
        vector_x = point_2[0] - point_1[0]
        vector_y = point_2[1] - point_1[1]
        vector = [vector_x], [vector_y]
        plt.quiver(*origin, *vector, angles='xy', scale_units='xy', scale=1, color='b')

# Set limits
plt.xlim(-1, max_x+10)
plt.ylim(-1, max_y+10)
plt.grid()
plt.axhline(0, color='black', lw=0.5)
plt.axvline(0, color='black', lw=0.5)
plt.gca().set_aspect('equal')

plt.title("Vector (2, 3)")
plt.xlabel("X")
plt.ylabel("Y")
plt.show()
