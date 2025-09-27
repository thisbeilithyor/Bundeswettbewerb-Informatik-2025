from Tree import Node

braces = "(()())"

root = Node()
braces = braces[1:(len(braces)-1)] #remove root node

def load_braces_into_tree(braces):
    nodes_history = []
    nodes_history.append(root)

    for brace in braces:
        if brace == "(":
            newNode = Node()
            nodes_history[-1].addChildren(newNode)
            nodes_history.append(newNode)
        if brace == ")":
            nodes_history.pop()

load_braces_into_tree(braces)

INITIAL_WIDTH = 100

connectors = []

currentNode = root
node_history = []
node_history.append(currentNode)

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


siblings_history = []
def calculate_siblings(currentNode):
    siblings_history = getSiblingsHistory(currentNode)
    
    for child in currentNode.children:
        if len(child.children) != 0:
            calculate_siblings(child)
        else:
            sum = 1
            for item in siblings_history:
                sum *= item
            connectors.append(INITIAL_WIDTH/sum)


calculate_siblings(currentNode)

print(connectors)

reverse_connectors = connectors[::-1]

print(reverse_connectors)

print(reverse_connectors == connectors)

def drehfreudig_test(connectors, reverse_connectors):
    if connectors == reverse_connectors:
        print("Der Baum ist drehfreudig :)")
    else:
        print("Der Baum ist nicht drehfreudig!")

drehfreudig_test(connectors, reverse_connectors)