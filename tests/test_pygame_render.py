import pytest
from environment import pygame_render

def floor_is_returns_floor_coordinates_around_tile(station, ticks):
    """Call update() the given number of ticks."""
    tile_coordinates = (2,2)
    floor_around = pygame_render.floor_is(tile_coordinates)

    assert floor_around == ((1, 2), (2, 1))