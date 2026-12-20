import pygame
from environment.layout import Tile
from environment.actions import MOVES, Action

tile_size = 128

PICTURE_FILES = {
    (Tile.FLOOR,   "plain"): "assets/floor.png",
    (Tile.COUNTER, "plain"): "assets/counter.png",
    (Tile.COUNTER, "front"): "assets/counter_front.png",
    (Tile.BLENDER, "full"): "assets/blender_full.png",
    (Tile.BLENDER, "plain"): "assets/blender_empty.png",
    (Tile.STOVE, "plain"): "assets/stove.png",
    (Tile.STOVE, "front"): "assets/stove_front.png",
}

FALLBACK_COLOUR = {
    Tile.FLOOR:    (117, 96, 69),
    Tile.COUNTER:  (61, 60, 58),
    Tile.TOMATO:   (199, 20, 38),
    Tile.MEAT:     (99, 24, 11),
    Tile.BREAD:    (163, 84, 15),
    Tile.WINDOW:   (72, 134, 219),
    Tile.BLENDER:  (128, 157, 196),
    Tile.PLATE:    (225, 237, 252),
    Tile.TRASHCAN: (34, 35, 36),
    Tile.STOVE:    (69, 71, 74),
}

def floor_is(layout, pos):
    floor_around = []
    for direction, offset in MOVES.items():
        dr = offset[0]
        dc = offset[1]
        neighbor = (dr + pos[0], dc + pos[1])
        if (layout.tile_at.get(neighbor) == Tile.FLOOR):
            floor_around.append(direction)
    return floor_around

def place_on_counter(layout, pictures_dict):
    for (r, c), tile in layout.tile_at.items():
        if tile == Tile.BLENDER:
            print()

def load_kitchen(layout):

    pictures = {}
    for key, filename in PICTURE_FILES.items():
        image = pygame.image.load(filename).convert_alpha()
        image = pygame.transform.scale(image, (tile_size, tile_size))
        pictures[key] = image

    picture_at = {}
    for (r, c), tile in layout.tile_at.items():
        if tile == Tile.FLOOR:
            style = "plain"
        else:
            floor_around = floor_is(layout, (r,c))
            if Action.DOWN in floor_around or (r == (layout.height - 1)):
                style = "front"
            else:
                style = "plain"

        picture = pictures.get((tile, style))
        if picture is None:
            picture = pictures.get((tile, "plain"))
        else:
            picture_at[(r,c)] = picture
    return picture_at


def draw(screen, state):

    picture_at = load_kitchen(state.layout)

    for (r,c), tile in state.layout.tile_at.items():
        tile_pos = [c*tile_size, r*tile_size, tile_size, tile_size]
        if (r,c) in picture_at:
            screen.blit(picture_at[(r,c)], tile_pos)
        else:
            pygame.draw.rect(screen, FALLBACK_COLOUR.get(tile), tile_pos)