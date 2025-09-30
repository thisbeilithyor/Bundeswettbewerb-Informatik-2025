class Node:
    def __init__(self):
        self.parent = None
        self.children = []
    
    def addChildren(self, child):
        child.parent = self
        self.children.append(child)

    def getNumberOfChildren(self):
        return len(self.children)
