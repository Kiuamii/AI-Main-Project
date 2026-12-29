from dataclasses import dataclass
from environment.actions import Action
from environment.layout import Layout, Tile
from environment import stations
from environment.orders import Order


#1657 most dramatic
SEED = 1798

@dataclass
class Chef:
    number: int
    pos: tuple
    facing: Action = Action.DOWN
    holding: object = None

# 
@dataclass
class GameState: # Håller koll på alla saker som ändrar på sig under spelet!!
    layout: Layout
    chefs: list
    station_at: dict
    orders: Order
    tick: int = 0
    

def new_game(layout):
    chefs = []
    for number, pos in sorted(layout.spawn.items()):
        chefs.append(Chef(number, pos))

    # Loadar spawnar in stationer och deras state
    station_at = {}
    for pos in layout.station_position[Tile.STOVE]:
        station_at[pos] = stations.Stove()
    for pos in layout.station_position[Tile.BLENDER]:
        station_at[pos] = stations.Blender()
    for pos in layout.station_position[Tile.COUNTER]:
        station_at[pos] = stations.WorkCounter() #borde räknas eftersom den måste veta om occupied eller inte
    for pos in layout.station_position[Tile.WINDOW]:
        station_at[pos] = stations.ServingWindow() 
    for pos in layout.station_position[Tile.WINDOW]:
        station_at[pos] = stations.ServingWindow()
    for pos in layout.station_position[Tile.TRASHCAN]:
        station_at[pos] = stations.Trashcan()  
    for pos in layout.station_position[Tile.BREAD]:
        station_at[pos] = stations.BreadDeposts() 
    for pos in layout.station_position[Tile.TOMATO]:
        station_at[pos] = stations.TomatoDeposts()
    for pos in layout.station_position[Tile.MEAT]:
        station_at[pos] = stations.MeatDeposts()
    for pos in layout.station_position[Tile.PLATE]:
        station_at[pos] = stations.PlateDeposts()

    # Gör order
    game_orders = Order()
    game_orders.generate_seed(SEED)


    return GameState(layout, chefs, station_at, game_orders)

if __name__ == "__main__":
    from environment.layout import load_layout
    print(new_game(load_layout("open")))


