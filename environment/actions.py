from enum import Enum

class Action(Enum):
    UP = "up"
    DOWN = "down"
    LEFT = "left"
    RIGHT = "right"
    PLACE = "place"
    PICKUP = "pick up"
    WAIT = "wait"

MOVES = {Action.UP: (-1, 0), Action.DOWN: (1, 0),
         Action.LEFT: (0, -1), Action.RIGHT: (0, 1)}

width = 7
height = 7

pos_x = 0
pos_y = 0


while True:
    for row in range(height):
        if row == pos_y:
            print("." * pos_x + "I" + "." * (width - pos_x - 1))
        else:
            print("." * width)
    print()

    key = input()

    if key == "a" and pos_x > 0:
        pos_x -= 1
    elif key == "d" and pos_x < width - 1:
        pos_x += 1
    elif key == "w" and pos_y > 0:
        pos_y -= 1
    elif key == "s" and pos_y < height - 1:
        pos_y += 1