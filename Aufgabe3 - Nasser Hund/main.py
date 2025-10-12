import numpy as np
import math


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

def calculate_distance(point1, point2):
    vector = point1 - point2
    d = math.sqrt((vector[0]**2)+(vector[1]**2))
    return d

def calculate_all_distances(path_list, lake_list):
    DISTANCES = []
    for path in path_list:
        Weg1 = np.array([path[0], path[1]])
        Weg2 = np.array([path[2], path[3]])

        for lake in lake_list:
            for coordinates in lake:
                start = np.array([coordinates[0], coordinates[1]])
                start_index = lake.index(coordinates)
                if start_index == len(lake)-1:
                    end_index = 0
                else:
                    end_index = start_index+1
                end = np.array([lake[end_index][0], lake[end_index][1]])
                
                Lake1 = start
                Lake2 = end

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
                                #möglicher Fehler hier?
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

with open("../Aufgabe3 - Nasser Hund/A3_NasserHund/hund03.txt", "r") as file:
    lines = file.readlines()

path_list, lake_list = load_file_into_lists(lines=lines)

path_list = transform_path_to_coordinates(path_list)
lake_list = transform_p_to_coordinates(lake_list)

DISTANCES = calculate_all_distances(path_list=path_list, lake_list=lake_list)

minimum = DISTANCES[0]

for item in DISTANCES:
    if item < minimum:
        minimum = item

print("Leinenlänge", minimum)