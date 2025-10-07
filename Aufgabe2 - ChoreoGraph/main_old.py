from Graph import Graph
import math
from Tree import TreeNode

total_bars = 24
total_choreos = 4

INITIAL_STATE = "ABCDEFGHIJKLMNOP"

choreos = [["Cycle_1", 1, "PABCDEFGHIJKLMNO"],
           ["Cycle_2", 2, "OPABCDEFGHIJKLMN"],
           ["Cycle_3", 3, "NOPABCDEFGHIJKLM"],
           ["Cycle_4", 4, "MNOPABCDEFGHIJKL"]]

transform_list = []

def getDifference(state: str):
    transformation_matrix = []
    for letter in INITIAL_STATE:
        index = state.find(letter)
        transformation_matrix.append(index)

    return transformation_matrix

#get difference to inital state
for choreo in choreos:
    transform_list.append(getDifference(choreo[2]))

def make_connections(graphObjects):
    index = 0
    while True:
        currentObject = graphObjects[index]
        for object in graphObjects:
        #    if object != currentObject: # der eigene knoten darf mehrmals hinteinander kommen -> dieses if also weglassen
            currentObject.addNeighbour(object)
        index = index + 1
        if len(graphObjects)-1 < index:
            break
    

def load_list_into_graph(choreos):
    graphObjects = []
    for choreo in choreos:
        newGraph = Graph(choreo[0], choreo[1])
        graphObjects.append(newGraph)
    
    make_connections(graphObjects)

    return graphObjects

graphObjects = load_list_into_graph(choreos=choreos)

print(graphObjects)
print(graphObjects[0].neighbours)
print(graphObjects[1].neighbours[0].name)

print(math.factorial(total_bars))

def create_solution_tree():
    root = TreeNode("root", 0)
    for graph in graphObjects:
        root.addChildren(graph)

    currentNode = root[0]
    for i in range(0, total_bars):
        for graph in graphObjects:
            currentNode.addChildren(graph)
        currentNode = 0
    pass


#cost_history = []
path_history = []
solutions = []

def sum_cost_history(path_history):
    sum = 0
    for element in path_history:
        sum += element
    return sum

for graph in graphObjects:
    path_history.append(graph)
    if sum_cost_history(path_history) == total_bars:
        solutions.append(path_history)
    for graph.neighbour in graph:
        pass



def move():
    pass