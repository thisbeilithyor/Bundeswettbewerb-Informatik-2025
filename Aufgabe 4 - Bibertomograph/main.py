import cv2
import numpy as np


def load_txtfile_into_program():
    with open('./A4_Bibertomograph/tomograph00.txt', 'r') as file:
        tomograph = file.readlines()

    #remove \n
    new_tomograph = []
    for line in tomograph:
        line = line.replace('\n', '')
        new_tomograph.append(line)
    tomograph = new_tomograph

    FIELDSIZE = int(tomograph[0])
    tomograph = tomograph[1:]

    #individual items
    new_tomograph = []
    for line in tomograph:
        line = line.split(' ')
        new_tomograph.append(line)
    tomograph = new_tomograph

    return FIELDSIZE, tomograph

def plot_field(FIELD, FIELDSIZE):
    square_size = 80
    plot_size = FIELDSIZE
    image_size = square_size * plot_size

    img = np.zeros((image_size, image_size, 3), dtype=np.uint8)
    for rowcounter, row in enumerate(FIELD):
        for scalarcounter, scalar in enumerate(row):
            top_left = (scalarcounter * square_size, rowcounter * square_size)
            bottom_right = ((scalarcounter+1) * square_size, (rowcounter+1) * square_size)
            if scalar == 0:
                color=(255, 255, 255)
            elif scalar == 1:
                color=(0, 255, 0)
            elif scalar == 2:
                color=(42, 42, 165)
            cv2.rectangle(img, top_left, bottom_right, color, thickness=-1)

    cv2.imwrite("Bibertomographie.png", img)

FIELDSIZE, tomograph = load_txtfile_into_program()
FIELD = np.zeros((FIELDSIZE, FIELDSIZE), dtype=np.uint8)

# zuerst alle Nuller feststellen
links_nach_rechts = tomograph[0]
oben_nach_unten = tomograph[1]
diagonal_linksoben_rechtsunten = tomograph[2]

for counter, item in enumerate(links_nach_rechts):
    item = int(item)
    if item == 0:
        FIELD[:, counter] = 2

for counter, item in enumerate(oben_nach_unten):
    item = int(item)
    if item == 0:
        FIELD[counter, :] = 2

for counter, item in enumerate(diagonal_linksoben_rechtsunten):
    item = int(item)
    if item == 0:
        if counter <= 7: # Nicht immer 8 groß!
            for c in range(0, counter+1):
                FIELD[c, counter-c] = 2
        else:
            for c in range(0, counter):
                pass

plot_field(FIELD=FIELD, FIELDSIZE=FIELDSIZE)
