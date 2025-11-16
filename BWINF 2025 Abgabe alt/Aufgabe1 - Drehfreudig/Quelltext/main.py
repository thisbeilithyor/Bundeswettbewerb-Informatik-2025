from Tree import Node
import sys
from draw import create_image
from helper import getSiblingsHistory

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

def calculate_connectors_width(currentNode):
    for child in currentNode.children:
        if len(child.children) != 0:
            calculate_connectors_width(child)
        else:
            siblings_history = getSiblingsHistory(currentNode)
            product = 1
            for item in siblings_history:
                product *= item
            connector_widths.append(INITIAL_WIDTH/product)

def get_connector_nodes(currentNode, connector_nodes):
    for node in currentNode.children:
        if len(node.children) != 0:
            get_connector_nodes(node, connector_nodes)
        else:
            connector_nodes.append(node)

def calculate_connectors_height(connector_nodes):
    heights = []

    max_depth = 0
    #find maximum depth
    for node in connector_nodes:
        sh = getSiblingsHistory(node)
        if len(sh) > max_depth:
            max_depth = len(sh)

    #calculate height
    for node in connector_nodes:
        sh = getSiblingsHistory(node)
        if len(sh) < max_depth:
            diff = max_depth - len(sh)
            node_height = NORMAL_HEIGHT * (1+diff)
            heights.append(node_height)
        else:
            heights.append(NORMAL_HEIGHT)
    
    return heights

def drehfreudig_test(connector_widths, reverse_connector_widths, connector_heights, reverse_connector_heights, filename, root):
    if (connector_widths == reverse_connector_widths) and (connector_heights == reverse_connector_heights):
        print("✅✅✅ --- " + str(filename)+" --- Der Baum ist drehfreudig :)")
        create_image(root, filename)
    else:
        print("❌❌❌ --- "+str(filename)+" --- Der Baum ist nicht drehfreudig!")

if __name__ == "__main__":
    filename = sys.argv[1]
    
    with open(filename, "r") as file:
        brackets= file.read()

    root = Node()
    brackets = brackets[1:(len(brackets)-1)] #root node entfernen

    load_brackets_into_tree(brackets)

    INITIAL_WIDTH = 100
    NORMAL_HEIGHT = 10

    #width
    connector_widths = []
    calculate_connectors_width(root)
    reverse_connector_widths = connector_widths[::-1]

    #height
    connector_nodes = []
    get_connector_nodes(root, connector_nodes)
    connector_heights = calculate_connectors_height(connector_nodes)
    reverse_connector_heights = connector_heights[::-1]

    drehfreudig_test(connector_widths, reverse_connector_widths, connector_heights, reverse_connector_heights, filename, root)