import pytest
from environment import pygame_render
from environment import layout

def test_floor_is_returns_floor_coordinates_around_tile():
    layout = layout.new_game(load_layout("open"))
    tile_coordinates = (2,2)
    floor_around = pygame_render.floor_is(layout, tile_coordinates)

    assert floor_around == {(1, 2), (2, 1)}