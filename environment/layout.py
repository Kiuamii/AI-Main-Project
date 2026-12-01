from pathlib import Path
from enum import Enum

PROJECT_ROOT = Path(__file__).resolve().parent.parent
LAYOUT_DIR = PROJECT_ROOT / "layout"

def load_layout(name):
    path = LAYOUT_DIR / f"{name}.txt"
    with open(path) as f:
        rows = f.read().splitlines()
    
    spawn = []
    stations_at = {}
    tile_at = {}

    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch == (1 or 2):
                spawn[int(ch)] = (r, c)
            tile = Tile(ch)
            tile_at[(r,c)] = tile
            stations_at[tile].append((r,c))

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

    