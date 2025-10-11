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

                for pointIndex, currentPoint in enumerate(points):
                    # check currentPoint
                    # erstmal überprüfen welche Gerade in betracht gezogen werden muss
                    # die Gerade, die in Betracht gezogen werden muss ist jene, bei der currentPoint kein Element ist
                    if pointIndex <= 1:
                        # currentPoint ist kein Element von v_w
                        # currentPoint ist Element von v_l

                        # hier testen ob ein nulldivider vorliegt
                        # grafisch bedeutet ein nulldivider eine gerade, die nicht in der form y = mx + t dargestellt werden kann, sondern mit x = somevalue
                        
                        if v_w[0] == 0:
                            x_p = Weg1[0] # das x von P kann nur die x-Koordinate eines Punktes auf der Gerade sein
                            y_p = currentPoint[1] # das y von P, ist einfach die y-Koordinate des currentPoint's

                            # checken ob y_p im bound ist;
                            # y1 <= y <= y2; oder andersherum (weil Punkt 1 auch über Punkt 2 sein kann), ist valid; alles außerhalb nicht valid
                            if not ((Weg1[1] <= y_p and y_p <= Weg2[1]) or (Weg1[1] >= y_p and y_p >= Weg2[1])):
                                continue   

                            # somit haben wir schon unseren Punkt P gefunden und können den Abstand berechnen
                            pointP = np.array([x_p, y_p])
                            d = calculate_distance(pointP, currentPoint)
                        else:   
                            # steigung von Weg1-Weg2 berechnen
                            # m_weg = Y-Weg / X-Weg
                            m_w = v_w[1] / v_w[0]

                            # wenn die Steigung des Weges = 0 ist, bedeutet das für den kürzesten Pfad zum Punkt L eine nicht definierbare Steigung! Edge-Case!
                            if m_w == 0:
                                # check ob sich der Punkt W im Bound befindet:
                                if not ((Weg1[0] <= currentPoint[0] and currentPoint[0] <= Weg2[0]) or (Weg1[0] >= currentPoint[0] and currentPoint[0] >= Weg2[0])):
                                    continue

                                # Distanz ist in diesem Edge-Case einfach y-oben - y-unten:
                                if Weg1[1] > currentPoint[1]:
                                    d = Weg1[1] - currentPoint[1]
                                else:
                                    d = currentPoint[1] - Weg1[1]

                            else:
                                # y = mx + t, t von v_w berechnen
                                # t = y - mx
                                # beliebigen Punkt, der Element von v_w ist einsetzen
                                # hier: Weg1
                                t_w = Weg1[1] - m_w*Weg1[0]

                                # Steigung m_p von currentPoint zu IntersectionPoint P
                                # m_w * m_p1 = -1, damit sie senkrecht aufeinander stehen
                                # m_p1 = -1 / m_w
                                m_p = -1 / m_w

                                # y = mx + t, t von v_p berechnen
                                # t = y - mx
                                t_p = currentPoint[1] - m_p*currentPoint[0]


                                # jetzt haben wir zwei lineare Funktionen
                                # y = m1*x + t1
                                # y = m2*x + t2
                                # y = y
                                # x = (t2 - t1) / (m1-m2)
                                x_p = (t_p - t_w) / (m_w - m_p) # Px

                                # checken ob es im bound ist; dumm hier
                                # x1 <= x <= x2; oder andersherum ist valid; alles außerhalb nicht valid
                                if not ((Weg1[0] <= x_p and x_p <= Weg2[0]) or (Weg1[0] >= x_p and x_p >= Weg2[0])):
                                    continue

                                # y von P berechnen
                                # x in erste Gleichung einsetzen
                                y_p = m_w * x_p + t_w# Py

                                # Abstand zu currentPoint berechnen
                                PointP = np.array([x_p, y_p])
                                d = calculate_distance(PointP, currentPoint)

                    else:
                        # hier testen ob ein nulldivider vorliegt
                        # grafisch bedeutet ein nulldivider eine gerade, die nicht in der form y = mx + t dargestellt werden kann, sondern mit x = somevalue
                        
                        if v_l[0] == 0:
                            x_p = Lake1[0] # das x von P kann nur die x-Koordinate eines Punktes auf der Gerade sein
                            y_p = currentPoint[1] # das y von P, ist einfach die y-Koordinate des currentPoint's

                            # checken ob y_p im bound ist;
                            # y1 <= y <= y2; oder andersherum (weil Punkt 1 auch über Punkt 2 sein kann), ist valid; alles außerhalb nicht valid
                            if not ((Lake1[1] <= y_p and y_p <= Lake2[1]) or (Lake1[1] >= y_p and y_p >= Lake2[1])):
                                continue   

                            # somit haben wir schon unseren Punkt P gefunden und können den Abstand berechnen
                            pointP = np.array([x_p, y_p])
                            d = calculate_distance(pointP, currentPoint)
                        else:   
                            # steigung von Lake1-Lake2 berechnen
                            # m_l = Y-Lake / X-Lake
                            m_l = v_l[1] / v_l[0]

                            # wenn die Steigung des Lake = 0 ist, bedeutet das für den kürzesten Pfad zum Punkt W eine nicht definierbare Steigung! Edge-Case!
                            if m_l == 0:
                                # check ob sich der Punkt W im Bound befindet:
                                if not ((Lake1[0] <= currentPoint[0] and currentPoint[0] <= Lake2[0]) or (Lake1[0] >= currentPoint[0] and currentPoint[0] >= Lake2[0])):
                                    continue

                                # Distanz ist in diesem Edge-Case einfach y-oben - y-unten:
                                if Lake1[1] > currentPoint[1]:
                                    d = Lake1[1] - currentPoint[1]
                                else:
                                    d = currentPoint[1] - Lake1[1]

                            else:
                                # y = mx + t, t von v_l berechnen
                                # t = y - mx
                                # beliebigen Punkt, der Element von v_l ist einsetzen
                                # hier: Lake1
                                t_l = Lake1[1] - m_w*Lake1[0]

                                # Steigung m_p von currentPoint zu IntersectionPoint P
                                # m_l * m_p1 = -1, damit sie senkrecht aufeinander stehen
                                # m_p1 = -1 / m_l
                                m_p = -1 / m_l

                                # y = mx + t, t von v_p berechnen
                                # t = y - mx
                                t_p = currentPoint[1] - m_p*currentPoint[0]


                                # jetzt haben wir zwei lineare Funktionen
                                # y = m1*x + t1
                                # y = m2*x + t2
                                # y = y
                                # x = (t2 - t1) / (m1-m2)
                                x_p = (t_p - t_l) / (m_l - m_p) # Px

                                # checken ob es im bound ist; dumm hier
                                # x1 <= x <= x2; oder andersherum ist valid; alles außerhalb nicht valid
                                if not ((Lake1[0] <= x_p and x_p <= Lake2[0]) or (Lake1[0] >= x_p and x_p >= Lake2[0])):
                                    continue

                                # y von P berechnen
                                # x in erste Gleichung einsetzen
                                y_p = m_l * x_p + t_l # Py

                                # Abstand zu currentPoint berechnen
                                PointP = np.array([x_p, y_p])
                                d = calculate_distance(PointP, currentPoint)    
                    DISTANCES.append(d)
    return DISTANCES

with open("../Aufgabe3 - Nasser Hund/A3_NasserHund/hund06.txt", "r") as file:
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