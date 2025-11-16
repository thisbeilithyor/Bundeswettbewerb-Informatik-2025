def getSiblingsHistory(node):
    siblings_history = []
    currentNode = node
    while True:
        siblings_history.append(currentNode.getNumberOfChildren())
        if currentNode.parent == None:
            break
        else:
            currentNode = currentNode.parent
    
    return siblings_history