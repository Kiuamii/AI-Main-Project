from environment.layout import Tile
from environment.actions import MOVES
from environment.actions import Action
from environment import items
from environment import stations
from shared.pathfinding import bfs


# Describe what is on a plate 

def plate_kind(plate): 
    has_tomato = False
    has_bread = False
    has_meat = False
    for ingredient in plate.holding:
        if isinstance(ingredient, items.Tomato):
            has_tomato = True
        if isinstance(ingredient, items.Bread):
            has_bread = True
        if isinstance(ingredient, items.Meat):
            has_meat = True

    if has_tomato:
        return "soup"
    if has_bread and has_meat:
        return "burger"
    if has_bread:
        return "bread"
    return "empty"


# belif that both ageenst are aware of 
class SharedBeliefs:

    def __init__(self, layout):
        self.layout = layout

        # positions[Tile.STOVE] = [(2, 3), (6, 2)]
        self.positions = {}
        for tile, position_list in layout.station_position.items():

            if tile == Tile.FLOOR:
                continue
            self.positions[tile] = list(position_list)

        # floor tile adjeste to the station to feed into the patyhfind
        self.goal_tiles = {}
        for tile, position_list in self.positions.items():

            for station_pos in position_list:
                self.goal_tiles[station_pos] = self.floor_next_to(station_pos)

        # Which station positions each chef can reach from its spawn 
        self.reachable = {}

        for chef_number, spawn in layout.spawn.items():

            reachable_positions = set()

            for station_pos, goals in self.goal_tiles.items():
                path = bfs(layout, spawn, goals)

                if path is not None:
                    reachable_positions.add(station_pos)

            self.reachable[chef_number] = reachable_positions

        # Counters that both chefs can reach (used for handover)
        self.mutual_counters = []
        for counter_pos in self.positions.get(Tile.COUNTER, []):

            reached_by_all = True

            for chef_number in self.reachable:

                if counter_pos not in self.reachable[chef_number]:
                    reached_by_all = False

            if reached_by_all and len(self.reachable) > 1:
                self.mutual_counters.append(counter_pos)


        #checks what map it is wheter it is split or not
        self.split = False
        reachable_sets = list(self.reachable.values())
        for positions in reachable_sets:
            if positions != reachable_sets[0]:
                self.split = True

        # what what each chef claims chef_number (task_name,target_pos)
        self.claims = {}

    # finds the floor next to the the positon 
    def floor_next_to(self, pos):
        floor_tiles = set()

        for offset in MOVES.values():
            row_change = offset[0]
            col_change = offset[1]
            neighbour = (pos[0] + row_change, pos[1] + col_change)

            if self.layout.tile_at.get(neighbour) == Tile.FLOOR:
                floor_tiles.add(neighbour)

        return floor_tiles

    def reachable_of_type(self, chef_number, tile):
        # All stations of one type that this chef can reach
        result = []
        for station_pos in self.positions.get(tile, []):

            if station_pos in self.reachable.get(chef_number, set()):
                result.append(station_pos)

        return result



    def claim(self, chef_number, task_name, target_pos):
        self.claims[chef_number] = (task_name, target_pos)

    def release(self, chef_number):
        if chef_number in self.claims:
            del self.claims[chef_number]


    # True if another chef has already claimed this task
    def claimed_by_other(self, chef_number, task_name, target_pos):
        
        for other_number, claimed in self.claims.items():

            if other_number == chef_number:
                continue
            if claimed == (task_name, target_pos):
                return True
            
        return False


# induvuial belifs 

class ChefBeliefs:

    def __init__(self, shared, my_number):

        self.shared = shared
        self.my_number = my_number

        # Me myself and I (the chef)
        self.my_pos = None
        self.my_facing = None
        self.my_holding = None

        # The other chef 
        self.other_number = None
        self.other_pos = None
        self.other_holding = None

        # the chefs knowledge of the stattions   {"pos": (3, 1), "in_use": True, "finished": False, "timer": 4, "item": <meat>}
        self.stoves = []
        self.blenders = []
        
        # the chefs knowledge of the counters and what on it {(2, 4): <item>, (6, 4): None}
        self.counters = {}

        # the chefs knwolede of the orders:  (name, time_remain), 
        self.orders = []
        self.order_count = {"soup": 0, "burger": 0}

        # items in thne world 
        self.tomato_count = 0
        self.meat_count = 0
        self.bread_count = 0
        self.empty_plate_count = 0

        # Memory 
        self.last_pos = None
        self.last_action = None

        # how long it has been blocked
        self.blocked_ticks = 0
        self.recent = []    # last 4 (action, position)

    def remember_action(self, action, had_task):

        self.last_had_action = had_task
        self.last_action = action

        i = (action, self.my_pos)     
        self.recent.append(i)          

        if len(self.recent) > 4:          
            self.recent.pop(0)             
        

    def update(self, state):

        self.update_chefs(state)
        self.update_blocked()
        self.update_stations(state)
        self.update_orders(state)
        self.update_counts(state)

   

    def update_chefs(self, state):

        for chef in state.chefs:

            if chef.number == self.my_number:
                self.my_pos = chef.pos
                self.my_facing = chef.facing
                self.my_holding = chef.holding
            else:
                self.other_number = chef.number
                self.other_pos = chef.pos
                self.other_holding = chef.holding


    def update_stations(self, state):

        self.stoves = []
        self.blenders = []
        self.counters = {}

        for pos, station in state.station_at.items():

            if isinstance(station, stations.Stove) or isinstance(station, stations.Blender):
                item = None

                if len(station.holding) > 0:
                    item = station.holding[0]

                info = {
                    "pos": pos,
                    "in_use": station.in_use,
                    "finished": station.finished,
                    "timer": station.timer,
                    "item": item,
                }

                if isinstance(station, stations.Stove):
                    self.stoves.append(info)
                else:
                    self.blenders.append(info)

            elif isinstance(station, stations.WorkCounter):
                if station.occupied:
                    self.counters[pos] = station.holding[0]
                else:
                    self.counters[pos] = None


    def update_orders(self, state):

        self.orders = []
        self.order_count = {"soup": 0, "burger": 0}

        for order in state.orders.order:

            self.orders.append((order.name, order.time_remain))
            self.order_count[order.name] += 1



    def update_counts(self, state):
        
        all_items = []

        for chef in state.chefs:

            if chef.holding is not None:
                all_items.append(chef.holding)

        for station in state.station_at.values():

            if isinstance(station, (stations.Stove, stations.Blender, stations.WorkCounter)):

                for item in station.holding:
                    all_items.append(item)

        # Also look inside plates
        ingredients = []
        for item in all_items:

            if isinstance(item, items.Plate):

                for ingredient in item.holding:
                    ingredients.append(ingredient)
            else:

                ingredients.append(item)

        self.tomato_count = 0
        self.meat_count = 0
        self.bread_count = 0

        for ingredient in ingredients:
            if isinstance(ingredient, items.Tomato):
                self.tomato_count += 1
            if isinstance(ingredient, items.Meat):
                self.meat_count += 1
            if isinstance(ingredient, items.Bread):
                self.bread_count += 1

        self.empty_plate_count = 0
        
        for item in all_items:
            if isinstance(item, items.Plate) and plate_kind(item) == "empty":
                self.empty_plate_count += 1

    # memory
    def is_stuck(self, action):
        actions = [a for a, pos in self.recent] + [action]
        positions = [pos for a, pos in self.recent] + [self.my_pos]

        if len(actions) < 5 or any(a not in MOVES for a in actions):
            return False

        shuffle = actions[0] == actions[2] == actions[4] and actions[1] == actions[3] and actions[0] != actions[1]
        
        freeze = len(set(actions)) == 1 and len(set(positions)) == 1
        return shuffle or freeze

    

    def update_blocked(self):

        was_blocked = False

        if self.last_action in MOVES and self.last_pos is not None:

            offset = MOVES[self.last_action]
            target = (self.last_pos[0] + offset[0], self.last_pos[1] + offset[1])

            target_is_floor = self.shared.layout.tile_at.get(target) == Tile.FLOOR

            if target_is_floor and self.my_pos == self.last_pos:
                was_blocked = True

        if self.last_action == Action.WAIT and self.last_had_action:
            was_blocked = True

        
        if was_blocked:
            self.blocked_ticks += 1
        else:
            self.blocked_ticks = 0

        self.last_pos = self.my_pos

    # where there are free counter space
    def free_counters(self):

        result = []
        for counter_pos, item in self.counters.items():
            if item is None and counter_pos in self.shared.reachable.get(self.my_number, set()):
                result.append(counter_pos)
        return result


    def free_mutual_counters(self):
        result = []
        for pos in self.shared.mutual_counters:
            if self.counters.get(pos) is None:
                result.append(pos)
        return result

     # reachable counters holding a plate of the specfieled kind 

    def counters_with_plate(self, kind):
       
        result = []
        for counter_pos, item in self.counters.items():
            if counter_pos not in self.shared.reachable.get(self.my_number, set()):
                continue
            if isinstance(item, items.Plate) and plate_kind(item) == kind:
                result.append(counter_pos)
        return result
