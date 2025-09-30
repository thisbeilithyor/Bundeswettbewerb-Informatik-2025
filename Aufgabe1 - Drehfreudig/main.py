from Tree import Node
import sys

def load_brackets_into_tree(brackets):
    nodes_history = []
    nodes_history.append(root)

    for bracket in brackets:
        if bracket == "(":
            newNode = Node()
            nodes_history[-1].addChildren(newNode)
            nodes_history.append(newNode)
        if bracket == ")":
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

def calculate_connectors_width(currentNode):
    for child in currentNode.children:
        if len(child.children) != 0:
            calculate_connectors_width(child)
        else:
            siblings_history = getSiblingsHistory(currentNode)
            product = 1
            for item in siblings_history:
                product *= item
            connectors.append(INITIAL_WIDTH/product)

def drehfreudig_test(connectors, reverse_connectors, filename):
    if connectors == reverse_connectors:
        print("✅✅✅ --- " + str(filename)+" --- Der Baum ist drehfreudig :)")
    else:
        print("❌❌❌ --- "+str(filename)+" --- Der Baum ist nicht drehfreudig!")

if __name__ == "__main__":
    filename = sys.argv[1]
    
    with open(filename, "r") as file:
        brackets= file.read()


    root = Node()
    brackets = brackets[1:(len(brackets)-1)] #remove root node

    load_brackets_into_tree(brackets)

    INITIAL_WIDTH = 100

    connectors = []

    calculate_connectors_width(root)

    reverse_connectors = connectors[::-1]

    drehfreudig_test(connectors, reverse_connectors, filename)