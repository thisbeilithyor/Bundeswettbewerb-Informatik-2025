class Graph:
    def __init__(self, name, totalBars):
        self.name = name
        self.totalBars = totalBars
        self.neighbours = []

    def addNeighbour(self, node):
        self.neighbours.append(node)