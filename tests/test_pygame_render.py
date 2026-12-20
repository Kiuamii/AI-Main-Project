from environment import pygame_render
from environment.layout import load_layout
from environment.actions import Action


def test_floor_is_finds_floor_above_and_left_of_island_corner():
    layout = load_layout("open")
    floor_around = pygame_render.floor_is(layout, (2, 2))

    assert floor_around == [Action.UP, Action.LEFT]