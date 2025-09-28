from Tree import Node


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

def drehfreudig_test(connectors, reverse_connectors, filename):
    if connectors == reverse_connectors:
        print("✅✅✅ --- " + str(filename)+" --- Der Baum ist drehfreudig :)")
    else:
        print("❌❌❌ --- "+str(filename)+" --- Der Baum ist nicht drehfreudig!")

for filenumber in range(1, 16):
    if filenumber < 10:
        filenumber = "0" + str(filenumber)
    filename = "./A1_Drehfreudig/drehfreudig"+str(filenumber)+".txt"
    with open(filename, "r") as file:
        braces = file.read()


    root = Node()
    braces = braces[1:(len(braces)-1)] #remove root node

    load_braces_into_tree(braces)

    INITIAL_WIDTH = 100

    connectors = []

    currentNode = root
    node_history = []
    node_history.append(currentNode)

    siblings_history = []

    calculate_siblings(currentNode)

    reverse_connectors = connectors[::-1]

    drehfreudig_test(connectors, reverse_connectors, filename)