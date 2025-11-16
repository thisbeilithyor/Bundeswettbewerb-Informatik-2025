import cv2
import numpy as np
from helper import getSiblingsHistory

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

def create_image(root, filename):
    width, height = 1200, 800
    rect_color = (0, 200, 100)
    border_color = (0, 0, 0)
    ball_color = (0, 0, 255)

    #weißes Bild
    img = np.ones((height, width, 3), dtype=np.uint8) * 255

    #maximale Tiefe berechnen
    global max_depth
    max_depth = 0
    max_depth = get_max_depth(root)

    rect_height = int((height/2) / (max_depth-0.5)) #-0.5, da die mittlere Row sich "überlappt", bzw. gleich ist

    def draw_node(node, x_start, y_start, total_width, level, parent_circle):
        y_end = y_start + rect_height
        
        if len(node.children) == 0 and y_end < (height/2):
            y_end = height/2
            difference = y_end - y_start
            print(y_end)
            print(y_start)
            y_end = 2*difference + y_start #damit rect ganz gezeichnet wird
            print(y_end)

        #Rechteck zeichnen (gefüllt + Rahmen)
        cv2.rectangle(img, (int(x_start), int(y_start)),
                      (int(x_start + total_width), int(y_end)),
                      rect_color, thickness=-1)
        cv2.rectangle(img, (int(x_start), int(y_start)),
                      (int(x_start + total_width), int(y_end)),
                      border_color, thickness=1)
        
        #Punkt zeichnen
        circleX = int(x_start + (total_width/2))-2
        circleY = y_start+10
        cv2.circle(img, center=(circleX, circleY), radius=5, color=ball_color, thickness=-1)

        #Verbindungslinie zum Elternknoten zeichnen
        if parent_circle: cv2.line(img, (circleX, circleY), parent_circle, (255, 0, 0), 2)

        #Falls Kindknoten vorhanden → Breite aufteilen
        if len(node.children) > 0:
            num_children = len(node.children)
            child_width = total_width / num_children
            for i, child in enumerate(node.children):
                new_x = x_start + i * child_width
                new_y = y_end
                draw_node(child, new_x, new_y, child_width, level + 1, (circleX, circleY))

    #Wurzel zeichnen
    draw_node(root, 0, 0, width, 1, None)
    
    def draw_node_rotation(node, x_start, y_start, total_width, level, parent_circle, draw):
        y_end = y_start - rect_height
        
        if len(node.children) == 0 and y_end > (height/2):
            y_end = height/2
        
        if(draw):
            cv2.rectangle(img, (int(x_start), int(y_start)),
                        (int(x_start + total_width), int(y_end)),
                        rect_color, thickness=-1)
            cv2.rectangle(img, (int(x_start), int(y_start)),
                        (int(x_start + total_width), int(y_end)),
                        border_color, thickness=1)
            
        circleX = int(x_start + (total_width/2))-2
        circleY = y_start-10       
        cv2.circle(img, center=(circleX, circleY), radius=5, color=ball_color, thickness=-1)
        
        #Verbindungslinie zum Elternknoten zeichnen
        if parent_circle: cv2.line(img, (circleX, circleY), parent_circle, (255, 0, 0), 2)
        
        #Falls Kindknoten vorhanden → Breite aufteilen
        if len(node.children) > 0:
            num_children = len(node.children)
            child_width = total_width / num_children
            children_reverse = node.children[::-1]
        
            parent_circle = (circleX, circleY)

            for i, child in enumerate(children_reverse):
                new_x = x_start + i * child_width
                new_y = y_end
                draw = True

                #Falls der Knoten ein Blatt ist, wurde dieser bereits von draw_node gezeichnet
                #Die Einzeichnung der Linie und des Circles ist trotzdem notwendig
                if len(child.children) == 0:
                    draw = False

                draw_node_rotation(child, new_x, new_y, child_width, level+1, (circleX, circleY), draw)


    draw_node_rotation(root, 0, height -1, width, 1, None, True)

    #Bild speichern
    output_filename = "image"+filename[-6:-4]+".png"
    cv2.imwrite(output_filename, img)
    print(f"Zusätzliche Info: Baum-Bild gespeichert unter: {output_filename}")