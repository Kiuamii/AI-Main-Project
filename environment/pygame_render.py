import pygame
from environment.layout import Tile
from environment.actions import MOVES

tile_size = 128
kitchen_loaded = 0
# font = pygame.font.Font(None, size=30)

def floor_is(layout, pos):
    floor_around = []
    for dr, dc in MOVES.items():
        neighbor = (dr + pos[0], dc + pos[1])
        if layout.tile_at.get(neighbor) == Tile.FLOOR:
            floor_around.append((dr, dc))
    return floor_around

        
def load_kitchen(screen, state):

    for (r, c), tile in state.layout.tile_at.items():
        tile_pos = [c*tile_size, r*tile_size, tile_size, tile_size]

        floor = pygame.image.load("assets/floor.png").convert_alpha()
        floor_img = pygame.transform.scale(floor, (tile_size, tile_size))

        counter = pygame.image.load("assets/counter.png").convert_alpha()
        counter_img = pygame.transform.scale(counter, (tile_size, tile_size))

        match tile:
            case Tile.FLOOR:
                pygame.draw.rect(screen, (117, 96, 69), tile_pos)
                screen.blit(floor_img, tile_pos)

            case Tile.COUNTER:
                pygame.draw.rect(screen, (61, 60, 58), tile_pos)
                screen.blit(counter_img, tile_pos)
            case Tile.TOMATO:
                pygame.draw.rect(screen, (199, 20, 38), tile_pos)
            case Tile.MEAT:
                pygame.draw.rect(screen, (99, 24, 11), tile_pos)
            case Tile.BREAD:
                pygame.draw.rect(screen, (163, 84, 15), tile_pos)
            case Tile.WINDOW:
                pygame.draw.rect(screen, (72, 134, 219), tile_pos)
            case Tile.BLENDER:
                pygame.draw.rect(screen, (128, 157, 196), tile_pos)
            case Tile.PLATE:
                pygame.draw.rect(screen, (225, 237, 252), tile_pos)
            case Tile.TRASHCAN:
                pygame.draw.rect(screen, (34, 35, 36), tile_pos)
            case Tile.STOVE:
                pygame.draw.rect(screen, (69, 71, 74), tile_pos)

    kitchen_loaded = 1
    return kitchen_loaded


def draw(screen, state, kitchen_loaded):

    if kitchen_loaded == 0:
        load_kitchen(screen, state)

    for (r, c), plate in state.layout.tile_at.items():
        plate_pos = [c*tile_size, r*tile_size, tile_size, tile_size]

      #  plate = pygame.image.load("assets/plate.png").convert_alpha() # DOES NOT EXIST YET
      #  plate_img = pygame.transform.scale(plate, (tile_size, tile_size))

        if plate == Tile.PLATE:
                pygame.draw.rect(screen, (225, 237, 252), plate_pos)