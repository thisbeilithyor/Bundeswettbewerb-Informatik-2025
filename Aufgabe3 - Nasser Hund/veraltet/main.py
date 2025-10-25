import numpy as np
import math
import sys

def load_file_into_lists(lines):
    path_list = []
    lake_list = []
    index = 0

    path_iterations = int(lines[index])
    index += 1

    for _ in range(path_iterations):
        path_list.append(lines[index])
        index += 1

    number_of_lakes = int(lines[index])
    index += 1

    for _ in range(number_of_lakes):
        lake_length = int(lines[index])
        index += 1

        lake = []
        for _ in range(lake_length):
            lake.append(lines[index])
            index += 1

        lake_list.append(lake)

    return path_list, lake_list

def parse_coordinates(lines):
    return [[int(x) for x in line.strip().split()] for line in lines]

def parse_nested_coordinates(nested_lines):
    return [parse_coordinates(group) for group in nested_lines]

def calculate_distance(point1, point2):
    vector = point1 - point2
    d = math.sqrt((vector[0]**2)+(vector[1]**2))
    return d

def get_Lake1_and_Lake2(lake, coordinates):
    Lake1 = np.array([coordinates[0], coordinates[1]])
    start_index = lake.index(coordinates)
    if start_index == len(lake)-1:
        end_index = 0
    else:
        end_index = start_index+1
    Lake2 = np.array([lake[end_index][0], lake[end_index][1]])   

    return Lake1, Lake2

def calculate_all_distances(path_list, lake_list):
    DISTANCES = []
    for path in path_list:
        Weg1 = np.array([path[0], path[1]])
        Weg2 = np.array([path[2], path[3]])

        for lake in lake_list:
            for coordinates in lake:
                Lake1, Lake2 = get_Lake1_and_Lake2(lake=lake, coordinates=coordinates)

                points = [Lake1, Lake2, Weg1, Weg2]

                v_w = Weg2 - Weg1
                v_l = Lake2 - Lake1

                #Punkt zu Punkt berechnen, später checken, ob es eine kürzere Entfernung gibt
                DISTANCES.append(calculate_distance(Weg1, Lake1))
                DISTANCES.append(calculate_distance(Weg2, Lake1))
                DISTANCES.append(calculate_distance(Weg1, Lake2))
                DISTANCES.append(calculate_distance(Weg2, Lake2))

                for i, currentPoint in enumerate(points):
                    if i <= 1:
                        v = v_w
                        A1, A2 = Weg1, Weg2 #Benennung noch anpassen
                    else:
                        v = v_l
                        A1, A2 = Lake1, Lake2

                    if v[0] == 0:  #Vertikale Linie
                        x_p = A1[0]
                        y_p = currentPoint[1]

                        if not (min(A1[1], A2[1]) <= y_p <= max(A1[1], A2[1])):
                            continue

                        P = np.array([x_p, y_p])
                        d = calculate_distance(P, currentPoint)

                    else:
                        m = v[1] / v[0]

                        if m == 0:  #Horizontale Linie
                            if not (min(A1[0], A2[0]) <= currentPoint[0] <= max(A1[0], A2[0])):
                                continue

                            d = abs(A1[1] - currentPoint[1])

                        else:
                            t_line = A1[1] - m * A1[0]
                            m_perp = -1 / m
                            t_perp = currentPoint[1] - m_perp * currentPoint[0]

                            x_p = (t_perp - t_line) / (m - m_perp)

                            if not (min(A1[0], A2[0]) <= x_p <= max(A1[0], A2[0])):
                                continue

                            y_p = m * x_p + t_line
                            P = np.array([x_p, y_p])
                            d = calculate_distance(P, currentPoint)

                    DISTANCES.append(d)
    return DISTANCES

filename = sys.argv[1]
with open(filename, "r") as file:
    lines = file.readlines()

path_list, lake_list = load_file_into_lists(lines=lines)

path_list = parse_coordinates(path_list)
lake_list = parse_nested_coordinates(lake_list)

DISTANCES = calculate_all_distances(path_list=path_list, lake_list=lake_list)

minimum = DISTANCES[0]

for item in DISTANCES:
    if item < minimum:
        minimum = item

print("Leinenlänge", minimum)