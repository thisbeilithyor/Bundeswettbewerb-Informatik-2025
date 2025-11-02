from Tree import Node
import sys
import cv2
import numpy as np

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

max_depth = 0

def get_max_depth(currentNode):
    global max_depth
    '''
        Gibt die maximale Tiefe der Hierachie zurück
    '''
    for child in currentNode.children:
        if len(child.children) != 0:
            get_max_depth(child)
        else:
            sh = getSiblingsHistory(child)
            if max_depth < len(sh):
                max_depth = len(sh)
    return max_depth

def get_siblings_history_pt2(currentNode):
    siblings_history = []
    while True:
        if currentNode.parent != None:
            parentNode = currentNode.parent
            siblings_history.append(parentNode.getNumberOfChildren())
            currentNode = parentNode
        else:
            break
    
    siblings_history.insert(0, 1)

    return siblings_history

def create_image2(root):
    width, height = 1200, 800
    rect_color = (0, 200, 100)
    border_color = (0, 0, 0)

    # Leeres weißes Bild
    img = np.ones((height, width, 3), dtype=np.uint8) * 255

    # maximale Tiefe berechnen
    global max_depth
    max_depth = 0
    max_depth = get_max_depth(root)

    rect_height = int((height/2) / max_depth)

    # interne rekursive Funktion
    def draw_node(node, x_start, y_start, total_width, level):
        y_end = y_start + rect_height
        
        if len(node.children) == 0 and y_end < (height/2):
            y_end = height/2

        # Rechteck zeichnen (gefüllt + Rahmen)
        cv2.rectangle(img, (int(x_start), int(y_start)),
                      (int(x_start + total_width), int(y_end)),
                      rect_color, thickness=-1)
        cv2.rectangle(img, (int(x_start), int(y_start)),
                      (int(x_start + total_width), int(y_end)),
                      border_color, thickness=2)

        # Falls Kindknoten vorhanden → Breite aufteilen
        if len(node.children) > 0:
            num_children = len(node.children)
            child_width = total_width / num_children
            for i, child in enumerate(node.children):
                new_x = x_start + i * child_width
                new_y = y_end
                draw_node(child, new_x, new_y, child_width, level + 1)

    # Wurzel zeichnen
    draw_node(root, 0, 0, width, 1)
    
    def draw_node_rotation(node, x_start, y_start, total_width, level):
        y_end = y_start - rect_height
        
        if len(node.children) == 0 and y_end > (height/2):
            y_end = height/2
        
        cv2.rectangle(img, (int(x_start), int(y_start)),
                      (int(x_start + total_width), int(y_end)),
                      rect_color, thickness=-1)
        cv2.rectangle(img, (int(x_start), int(y_start)),
                      (int(x_start + total_width), int(y_end)),
                      border_color, thickness=2)
        
        if len(node.children) > 1:
            num_children = len(node.children)
            child_width = total_width / num_children
            children_reverse = node.children[::-1]
            for i, child in enumerate(children_reverse):
                new_x = x_start + i * child_width
                new_y = y_end
                draw_node_rotation(child, new_x, new_y, child_width, level+1)

    draw_node_rotation(root, 0, height, width, 1)

    # Bild speichern
    output_filename = "baum_visualisierung.png"
    cv2.imwrite(output_filename, img)
    print(f"Zusätzliche Info: Baum-Bild gespeichert unter: {output_filename}")

def drehfreudig_test(connectors, reverse_connectors, filename, root):
    if connectors == reverse_connectors:
        print("✅✅✅ --- " + str(filename)+" --- Der Baum ist drehfreudig :)")
        create_image2(root)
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

    drehfreudig_test(connectors, reverse_connectors, filename, root)