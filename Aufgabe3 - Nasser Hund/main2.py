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


def transform_to_coordinates(str_list):
    return [[int(n) for n in line.strip().split()] for line in str_list]


def transform_lakes_to_coordinates(lakes_str_list):
    return [transform_to_coordinates(lake) for lake in lakes_str_list]


def calculate_distance(p1, p2):
    return np.linalg.norm(p1 - p2)


def point_on_segment(p, a, b):
    return (
        min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and
        min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
    )


def perpendicular_distance(point, seg_start, seg_end):
    seg_vec = seg_end - seg_start
    point_vec = point - seg_start

    seg_len_sq = np.dot(seg_vec, seg_vec)
    if seg_len_sq == 0:
        return calculate_distance(point, seg_start)

    t = np.dot(point_vec, seg_vec) / seg_len_sq
    t = max(0, min(1, t))
    projection = seg_start + t * seg_vec

    return calculate_distance(point, projection)


def calculate_all_distances(paths, lakes):
    distances = []

    for path in paths:
        p1, p2 = np.array(path[:2]), np.array(path[2:])
        for lake in lakes:
            for i in range(len(lake)):
                l1 = np.array(lake[i])
                l2 = np.array(lake[(i + 1) % len(lake)])  # wrap around for polygon

                # Distance from lake segment to path segment endpoints
                distances.append(perpendicular_distance(l1, p1, p2))
                distances.append(perpendicular_distance(l2, p1, p2))
                # Distance from path segment to lake segment endpoints
                distances.append(perpendicular_distance(p1, l1, l2))
                distances.append(perpendicular_distance(p2, l1, l2))

    return distances


# Load and parse the input file
with open("../Aufgabe3 - Nasser Hund/A3_NasserHund/hund03.txt", "r") as file:
    lines = file.readlines()

raw_paths, raw_lakes = load_file_into_lists(lines)
paths = transform_to_coordinates(raw_paths)
lakes = transform_lakes_to_coordinates(raw_lakes)

# Calculate minimum distance (i.e. required leash length)
distances = calculate_all_distances(paths, lakes)
min_leash_length = min(distances)

print("Leinenlänge", min_leash_length)
