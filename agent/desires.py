from environment.layout import Tile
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


    def other_doing(self, task_name):

        claim = self.beliefs.shared.claims.get(self.beliefs.other_number)

        return claim is not None and claim[0] == task_name

    #what other doing but has not starded so the item in imenet
    def pending(self, task_name):

        if self.other_doing(task_name) and self.beliefs.other_holding is None:
            return 1
        return 0        



    # frågar om man behöver statrta på en ny order

    def soup_needed(self):

        started = self.beliefs.tomato_count + self.pending("blend_tomato") + self.pending("handover_tomato_raw")
        return started < self.beliefs.order_count["soup"]

    def meat_needed(self):

        started = self.beliefs.meat_count + self.pending("cook_meat") + self.pending("handover_meat_raw")
        return started < self.beliefs.order_count["burger"]

    def bread_needed(self):

        return self.beliefs.bread_count + self.pending("plate_bread") < self.beliefs.order_count["burger"]

    def plated_count(self):
        count = 0

        all_items = list(self.beliefs.counters.values())
        all_items.append(self.beliefs.my_holding)
        all_items.append(self.beliefs.other_holding)


        for item in all_items:
            if item_name(item) in ("plate_soup", "plate_bread", "plate_burger"):
                count += 1

        return count



    def plate_needed(self):

        on_the_way = self.pending("put_plate") + self.pending("handover_plate_empty")

        if self.beliefs.empty_plate_count + on_the_way > 0:
            return False
        
        orders = self.beliefs.order_count["soup"] + self.beliefs.order_count["burger"]
        return self.plated_count() < orders

    # when one can not no the next step needed but the other chef can reach i

    def should_hand_over(self, name):

        if not self.beliefs.shared.split or name not in NEXT_STATION:
            return False
        tile = NEXT_STATION[name]

        return not self.can_reach_type(tile) and self.other_can_reach_type(tile)

    # when yiu hvae be stuck for a while and you number i higher yiyu give way. lower number gets prio
    def should_step_aside(self):

        if self.beliefs.other_number is None:
            return False
        
        return self.beliefs.blocked_ticks >= 2 and self.beliefs.my_number > self.beliefs.other_number

     # an item is useless if there is no open order for its dish
    def is_useful(self, name):

        dish = DISH_OF.get(name)

        if dish is None:
            return True
        
        return self.beliefs.order_count[dish] > 0

    # if chain

    def update(self):

        b = self.beliefs
        tasks = []
        empty = self.hands_empty()
        held = item_name(b.my_holding)

        if self.should_step_aside():
            tasks.append("give_way")

        # something in my hands that can't go further here
        if not empty:
            if not self.is_useful(held) and self.can_reach_type(Tile.TRASHCAN):
                tasks.append("trash")
            if self.should_hand_over(held) and len(b.free_mutual_counters()) > 0:
                tasks.append("handover")

        # serve
        if self.can_reach_type(Tile.WINDOW):
            for dish in ("soup", "burger"):
                if b.order_count[dish] > 0:
                    if self.holding("plate_" + dish):
                        tasks.append("serve")
                    elif empty and len(b.counters_with_plate(dish)) > 0 and not self.other_doing("serve"):
                        tasks.append("serve")

        # burger
        if len(b.counters_with_plate("bread")) > 0:
            if self.holding("meat_cooked"):
                tasks.append("plate_meat")
            elif empty and not self.other_doing("plate_meat") and (
                    self.finished_on(b.stoves, "meat_cooked") or self.counter_has("meat_cooked")):
                tasks.append("plate_meat")

        if len(b.counters_with_plate("empty")) > 0:
            if self.holding("bread"):
                tasks.append("plate_bread")
            elif empty and (self.counter_has("bread") or (self.bread_needed() and self.can_reach_type(Tile.BREAD))):
                tasks.append("plate_bread")

        if self.free_station(b.stoves):
            if self.holding("meat_raw"):
                tasks.append("cook_meat")
            elif empty and (self.counter_has("meat_raw") or (self.meat_needed() and self.can_reach_type(Tile.MEAT))):
                tasks.append("cook_meat")

        # soup
        if len(b.counters_with_plate("empty")) > 0:
            if self.holding("tomato_cooked"):
                tasks.append("plate_soup")
            elif empty and not self.other_doing("plate_soup") and (
                    self.finished_on(b.stoves, "tomato_cooked") or self.counter_has("tomato_cooked")):
                tasks.append("plate_soup")

        if self.free_station(b.stoves):
            if self.holding("tomato_blended"):
                tasks.append("cook_tomato")
            elif empty and not self.other_doing("cook_tomato") and (
                    self.finished_on(b.blenders, "tomato_blended") or self.counter_has("tomato_blended")):
                tasks.append("cook_tomato")

        if self.free_station(b.blenders):
            if self.holding("tomato_raw"):
                tasks.append("blend_tomato")
            elif empty and (self.counter_has("tomato_raw") or (self.soup_needed() and self.can_reach_type(Tile.TOMATO))):
                tasks.append("blend_tomato")

        # plates
        if b.shared.split:
            if len(b.free_mutual_counters()) > 0 and self.can_reach_type(Tile.PLATE):
                if self.holding("plate_empty") or (empty and self.plate_needed()):
                    tasks.append("handover_plate_empty")
        elif len(b.free_counters()) > 0:
            if self.holding("plate_empty"):
                tasks.append("put_plate")
            elif empty and self.plate_needed() and self.can_reach_type(Tile.PLATE):
                tasks.append("put_plate")

        # split map
        
        if empty and b.shared.split and len(b.free_mutual_counters()) > 0:

            if self.should_hand_over("meat_raw") and self.meat_needed() and self.can_reach_type(Tile.MEAT):
                tasks.append("handover_meat_raw")

            if self.should_hand_over("tomato_raw") and self.soup_needed() and self.can_reach_type(Tile.TOMATO):
                tasks.append("handover_tomato_raw")

            for name in ("tomato_blended", "tomato_cooked", "meat_cooked"):
                finished_here = self.finished_on(b.blenders, name) or self.finished_on(b.stoves, name)
                if self.should_hand_over(name) and (finished_here or self.private_counter_has(name)):
                    tasks.append("handover_" + name)

            for name in ("plate_bread", "plate_soup", "plate_burger"):
                if self.should_hand_over(name) and self.private_counter_has(name):
                    tasks.append("handover_" + name)

        if empty and b.shared.split and len(b.free_mutual_counters()) <= 1:

            private_free = []
            for pos in b.free_counters():
                if pos not in b.shared.mutual_counters:
                    private_free.append(pos)

            if len(private_free) > 0:
                for pos in b.shared.mutual_counters:

                    name = item_name(b.counters.get(pos))

                    if name not in NEXT_STATION:
                        continue

                    tile = NEXT_STATION[name]
                    if self.can_reach_type(tile) and not self.other_can_reach_type(tile):
                        
                        tasks.append("take_" + name)

        # holding something no task above can use -> put it down
        if not empty and len(tasks) == 0 and len(b.free_counters()) > 0:
            tasks.append("stash")

        # remove duplicates (serve can be added twice) but keep the order
        self.possible_tasks = []
        for task in tasks:
            if task not in self.possible_tasks:
                self.possible_tasks.append(task)

        return self.possible_tasks