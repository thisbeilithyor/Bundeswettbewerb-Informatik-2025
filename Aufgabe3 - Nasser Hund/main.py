import numpy as np
import math

with open("../Aufgabe3 - Nasser Hund/A3_NasserHund/hund01.txt", "r") as file:
    lines = file.readlines()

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

print(path_list)
print(lake_list)

def transform_path_to_coordinates(orginalList):
    new_list = []
    for e in orginalList:
        e = e.rstrip('\n')
        e = [int(x) for x in e.split(' ')]
        new_list.append(e)
    return new_list

def transform_lake_to_coordinates(originalList):
    new_lake_list = []
    for lake in originalList:
        new_list = []
        for e in lake:
            e = e.rstrip('\n')
            e = [int(x) for x in e.split(' ')]
            new_list.append(e)
        new_lake_list.append(new_list)
    return new_lake_list



path_list = transform_path_to_coordinates(path_list)
lake_list = transform_lake_to_coordinates(lake_list)

print("paths", path_list)
print("lakes", lake_list)

def P(s, W1, W2):
    '''
        parametresierte Form
    '''
    return W1 + s * (W2-W1)

def Q(t, L1, L2):
    '''
        parametresierte Form
    '''
    return L1 + t * (L2 - L1)

def abstand(s, w1, w2, t, l1, l2):
    d = np.linalg.norm(P(s, w1, w2) - Q(t, l1, l2), ord=2) # ord=2 bedeutet: Euklidische Distanz
    print(d)
    return d

def calculate_s():
    
    pass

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

            v_w = Weg2 - Weg1
            v_l = Lake2 - Lake1

            # steigung von Weg1-Weg2 berechnen

            # m_weg = Y-Weg / X-Weg
            print(v_w)
            m_w = v_w[1] / v_w[0]
            print(m_w)

            # Steigung von Lake1 zu IntersectionPoint P
            # m_w * m_lake1 = -1, damit sie senkrecht aufeinander stehen
            # m_lake1 = -1 / m_w
            m_lake = -1 / m_w
            print(m_lake)

            # y = mx + t, t von v_w berechnen
            # t = y - mx
            # beliebigen Punkt, der Element von v_w ist einsetzen
            # hier: Weg1
            t_w = Weg1[1] - m_w*Weg1[0]
            print("t_w", t_w)

            # y = mx + t, t von v_lake berechnen
            # t = y - mx
            # beliebigen Punkt, der Element von v_l ist einsetzen
            # hier: Lake1
            t_l = Lake1[1] - m_lake*Lake1[0]
            print("t_l", t_l)

            # jetzt haben wir zwei lineare Funktionen
            # y = m1*x + t1
            # y = m2*x + t2
            # y = y
            # x = (t2 - t1) / (m1-m2)

            x = (t_l - t_w) / (m_w - m_lake) # Px

            print("x", x)

            # checken ob es im bound ist; dumm hier
            # x1 <= x <= x2, ist valid; alles außerhalb nicht valid
            # if not (Weg1[0] <= x and x <= Weg2[0]):
            #     continue

            # y von P berechnen
            # x in erste Gleichung einsetzen
            y = m_w * x + t_w# Py
            print("y", y)


            # Abstand zu Lake1 berechnen
            PointP = np.array([x, y])
            v_Lake1P = PointP - Lake1
            print(v_Lake1P)
            d = math.sqrt((v_Lake1P[0]**2 + v_Lake1P[1]**2))
            print(d)

            break
        break    
    
    break
