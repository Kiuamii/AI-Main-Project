import pygame
import layout

tile_size = 200

def draw(screen, state):

    for (r, c), tile in state.layout.tile_at.items():
        tile_pos = [c*state.tile_size, r*tile_size, tile_size, tile_size]

        match tile:
            case tile.FLOOR:
                pygame.draw.rect(screen, (117, 96, 69), tile_pos)
            case tile.COUNTER:
                pygame.draw.rect(screen, (117, 96, 69), tile_pos)
            case tile.TOMATO:
                pygame.draw.rect(screen, (117, 96, 69), tile_pos)
            case tile.MEAT:
                pygame.draw.rect(screen, (117, 96, 69), tile_pos)
            case tile.BREAD:
                pygame.draw.rect(screen, (117, 96, 69), tile_pos)