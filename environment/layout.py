from pathlib import Path
from enum import Enum
from dataclasses import dataclass
from collections import defaultdict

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

    