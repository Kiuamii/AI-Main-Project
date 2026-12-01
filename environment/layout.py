from pathlib import Path
from enum import Enum

PROJECT_ROOT = Path(__file__).resolve().parent.parent
LAYOUT_DIR = PROJECT_ROOT / "layout"

def load_layout(name):
    path = LAYOUT_DIR / f"{name}.txt"
    with open(path) as f:
        rows = f.read().splitlines()
    return rows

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

station_layout = {}

for row in load_layout("test"):
    pass # gör absoult inget ville bara inte ha en röd fil lol