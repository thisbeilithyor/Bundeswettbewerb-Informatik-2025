import numpy as np
import math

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

                points = []
                points.append(Lake1)
                points.append(Lake2)
                points.append(Weg1)
                points.append(Weg2)

                v_w = Weg2 - Weg1
                v_l = Lake2 - Lake1

                #immer Punkt zu Punkt berechnen, später checken, ob es eine kürzere Entfernung gibt
                DISTANCES.append(calculate_distance(Weg1, Lake1))
                DISTANCES.append(calculate_distance(Weg2, Lake1))
                DISTANCES.append(calculate_distance(Weg1, Lake2))
                DISTANCES.append(calculate_distance(Weg2, Lake2))

                for pointIndex, currentPoint in enumerate(points):
                    if pointIndex <= 1:
                        if v_w[0] == 0:
                            x_p = Weg1[0]
                            y_p = currentPoint[1]

                            if not ((Weg1[1] <= y_p and y_p <= Weg2[1]) or (Weg1[1] >= y_p and y_p >= Weg2[1])):
                                continue   

                            pointP = np.array([x_p, y_p])
                            d = calculate_distance(pointP, currentPoint)
                        else:   
                            m_w = v_w[1] / v_w[0]

                            if m_w == 0:
                                if not ((Weg1[0] <= currentPoint[0] and currentPoint[0] <= Weg2[0]) or (Weg1[0] >= currentPoint[0] and currentPoint[0] >= Weg2[0])):
                                    continue

                                if Weg1[1] > currentPoint[1]:
                                    d = Weg1[1] - currentPoint[1]
                                else:
                                    d = currentPoint[1] - Weg1[1]

                            else:
                                t_w = Weg1[1] - m_w*Weg1[0]

                                m_p = -1 / m_w

                                t_p = currentPoint[1] - m_p*currentPoint[0]

                                x_p = (t_p - t_w) / (m_w - m_p)

                                if not ((Weg1[0] <= x_p and x_p <= Weg2[0]) or (Weg1[0] >= x_p and x_p >= Weg2[0])):
                                    continue

                                y_p = m_w * x_p + t_w

                                PointP = np.array([x_p, y_p])
                                d = calculate_distance(PointP, currentPoint)

                    else:
                        if v_l[0] == 0:
                            x_p = Lake1[0]
                            y_p = currentPoint[1]

                            if not ((Lake1[1] <= y_p and y_p <= Lake2[1]) or (Lake1[1] >= y_p and y_p >= Lake2[1])):
                                continue   

                            pointP = np.array([x_p, y_p])
                            d = calculate_distance(pointP, currentPoint)
                        else:   
                            m_l = v_l[1] / v_l[0]

                            if m_l == 0:
                                if not ((Lake1[0] <= currentPoint[0] and currentPoint[0] <= Lake2[0]) or (Lake1[0] >= currentPoint[0] and currentPoint[0] >= Lake2[0])):
                                    continue

                                if Lake1[1] > currentPoint[1]:
                                    d = Lake1[1] - currentPoint[1]
                                else:
                                    d = currentPoint[1] - Lake1[1]

                            else:
                                t_l = Lake1[1] - m_l*Lake1[0]

                                m_p = -1 / m_l

                                t_p = currentPoint[1] - m_p*currentPoint[0]

                                x_p = (t_p - t_l) / (m_l - m_p)

                                if not ((Lake1[0] <= x_p and x_p <= Lake2[0]) or (Lake1[0] >= x_p and x_p >= Lake2[0])):
                                    continue

                                y_p = m_l * x_p + t_l

                                PointP = np.array([x_p, y_p])
                                d = calculate_distance(PointP, currentPoint)    
                    DISTANCES.append(d)
    return DISTANCES

with open("../Aufgabe3 - Nasser Hund/A3_NasserHund/hund02.txt", "r") as file:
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