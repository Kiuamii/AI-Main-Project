from dataclasses import dataclass, field
from environment.actions import Action
from environment.layout import Layout, Tile
from environment import stations

@dataclass
class Chef:
    number: int
    pos: tuple
    facing: Action = Action.DOWN
    holding: object = None

@dataclass
class GameState: # Håller koll på alla saker som ändrar på sig under spelet!!
    layout: Layout
    chefs: list
    station_at: dict
    tick: int = 0

def new_game(layout):
    chefs = []
    for number, pos in sorted(layout.spawn.items()):
        chefs.append(Chef(number, pos))

    station_at = {}
    for pos in layout.station_position[Tile.STOVE]:
        station_at[pos] = stations.Stove()
    for pos in layout.station_position[Tile.BLENDER]:
        station_at[pos] = stations.Blender()
    for pos in layout.station_position[Tile.COUNTER]:
        station_at[pos] = stations.WorkCounter() #borde räknas eftersom den måste veta om occupied eller inte

    return GameState(layout, chefs, station_at)

if __name__ == "__main__":
    from environment.layout import load_layout
    print(new_game(load_layout("open")))


