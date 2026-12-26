remove_from_orderfrom environment.layout import Tile
from agent.planner import item_name


# the station each item has to go to next
NEXT_STATION = {

    "tomato_raw": Tile.BLENDER,
    "tomato_blended": Tile.STOVE,
    "tomato_cooked": Tile.STOVE,     # basically to make the plate to be close to the stove
    "meat_raw": Tile.STOVE,
    "meat_cooked": Tile.STOVE,
    "plate_bread": Tile.STOVE,       # basically to make the plate to be close to the stove
    "plate_soup": Tile.WINDOW,
    "plate_burger": Tile.WINDOW,
}

# which dish an item belongs to (used for trash)
DISH_OF = {

    "tomato_raw": "soup",
    "tomato_blended": "soup",
    "tomato_cooked": "soup",
    "plate_soup": "soup",
    "meat_raw": "burger",
    "meat_cooked": "burger",
    "bread": "burger",
    "plate_bread": "burger",
    "plate_burger": "burger",
}


class ChefDesire():

    def __init__(self, beliefs):

        self.beliefs = beliefs
        self.possible_tasks = []

 # helpers ---------------------------------------------------------------------------------------------------

    def hands_empty(self):
        return self.beliefs.my_holding is None

    def holding(self, name):
        return item_name(self.beliefs.my_holding) == name

    def can_reach(self, pos):
        return pos in self.beliefs.shared.reachable.get(self.beliefs.my_number, set())

    def can_reach_type(self, tile):
        return len(self.beliefs.shared.reachable_of_type(self.beliefs.my_number, tile)) > 0

    def other_can_reach_type(self, tile):
        other = self.beliefs.other_number
        if other is None:
            return False
        return len(self.beliefs.shared.reachable_of_type(other, tile)) > 0

 # a reachable counter has this item on it
    def counter_has(self, name):

        for pos, item in self.beliefs.counters.items():

            if item_name(item) == name and self.can_reach(pos):
                return True
        return False   

 # a reachable stove/blender that not not in use
    def free_station(self, station_list):

        for info in station_list:

            if not info["in_use"] and self.can_reach(info["pos"]):

                return True
        return False

# a reachable stove/blender is done with this item
    def finished_on(self, station_list, name):

        for info in station_list:

            if info["finished"] and item_name(info["item"]) == name and self.can_reach(info["pos"]):
                return True
            
        return False    


# own counter that is non mutual 
    def private_counter_has(self, name):
        for pos, item in self.beliefs.counters.items():
            if item_name(item) == name and self.can_reach(pos) and pos not in self.beliefs.shared.mutual_counters:
                return True
        return False