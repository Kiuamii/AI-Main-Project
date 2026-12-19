import pygame
from environment.layout import Tile

tile_size = 100
# font = pygame.font.Font(None, size=30)

def draw(screen, state):

    for (r, c), tile in state.layout.tile_at.items():
        tile_pos = [c*tile_size, r*tile_size, tile_size, tile_size]

        floor = pygame.image.load("assets/floor.png").convert_alpha()
        floor_img = pygame.transform.scale(floor, (tile_size, tile_size))

        match tile:
            case Tile.FLOOR:
                pygame.draw.rect(screen, (117, 96, 69), tile_pos)
                screen.blit(floor_img, tile_pos)

            case Tile.COUNTER:
                pygame.draw.rect(screen, (61, 60, 58), tile_pos)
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