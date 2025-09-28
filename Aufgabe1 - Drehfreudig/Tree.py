class Node:
    def __init__(self):
        self.parent = None
        self.children = []
    
    def addChildren(self, child):
        child.parent = self
        self.children.append(child)

    def removeChildren(self, child):
        self.children.remove(child)

    def getNumberOfChildren(self):
        return len(self.children)
