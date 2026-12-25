from pathlib import Path
from enum import Enum
from dataclasses import dataclass
from collections import defaultdict
from environment.actions import MOVES

######################################################################
# FUNCTION DEFINITIONS:
# floor_is : Some counter tiles should have visible legs from an above perspective.
#            The function checks every tile in MOVES directions, UP, DOWN, LEFT, RIGHT,
#            and stores the directions where each tile has FLOOR around it. If there is
#            FLOOR below a counter, counter should be in "front" style.
######################################################################

@dataclass
class Layout:
    tile_at: dict
    station_position: dict
    spawn: dict
    height: int
    width: int

class Tile(Enum):
    FLOOR = "."
    COUNTER = "#"
    STOVE = "S"
    BLENDER = "N"
    BREAD = "B"
    MEAT = "M"
    TOMATO = "T"
    PLATE = "P"
    WINDOW = "W"
    TRASHCAN = "U"

PROJECT_ROOT = Path(__file__).resolve().parent.parent
LAYOUT_DIR = PROJECT_ROOT / "layout"

def floor_is(layout, pos):
    floor_around = []
    for direction, offset in MOVES.items():
        dr = offset[0]
        dc = offset[1]
        neighbor = (dr + pos[0], dc + pos[1])
        if (layout.tile_at.get(neighbor) == Tile.FLOOR):
            floor_around.append(direction)
    return floor_around

def load_layout(name):
    path = LAYOUT_DIR / f"{name}.txt"
    with open(path) as f:
        rows = f.read().splitlines()
    
    spawn = {}
    station_positions = defaultdict(list)
    tile_at = {}

    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch in "12":
                spawn[int(ch)] = (r, c)
                ch = "."
            tile = Tile(ch)
            tile_at[(r,c)] = tile
            station_positions[tile].append((r,c))

    return Layout(tile_at, station_positions, spawn,
                  height=len(rows), width=len(rows[0]))

    