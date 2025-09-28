class TreeNode:
    def __init__(self, name, totalBars):
        self.parent = None
        self.children = []
        self.name = name
        self.totalBars = totalBars
    
    def addChildren(self, child):
        child.parent = self
        self.children.append(child)

    def removeChildren(self, child):
        self.children.remove(child)

    def getNumberOfChildren(self):
        return len(self.children)
