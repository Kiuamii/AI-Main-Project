from enum import Enum

from environment import items
from environment.actions import Action, MOVES
from environment.layout import Tile, floor_is
from shared.pathfinding import bfs
from agent.beliefs import plate_kind

# actions = ("put_plate", "stash", "handover", "trash", "serve", 
#           "idle/step_aside", "blend_tomato", "cook_tomato", 
#           "plate_soup", "plate_bread", "cook_meat", "plate_meat") 
# TEMP for me to know what tasks exist"

# NOT UP TO DATE!!!!!!! FIX LATER !!!!!

############### FUNCTIONS DEFINITIONS #######################################################
# free_counters (helper): Looks for all counters that are unoccupied and puts them in a list.
# interactions_spots (helper): Looks for where chef has to stand to interact with a desired station 
#                               and what direction the chef must face to be able to interact with it.
# advance (helper): Returns a status flag. RUNNING, FAILED, DONE for task completion.
#                                   A step is a subtask towards finishing a greater task. num_steps is
#                                   the number of subtasks in a task. The step counter is either reset 
#                                   if a task is changed, or incremented if a subtask is complete (INTERACTION).
# approach_and_interact (helper): It pathfinds to the desired tile, then depending on the output
#                                 of the pathfinding returns where to go, or what to do:
#                                 If bfs finds no path: do nothing
#                                 If bfs finds [], chef is standing on goal, INTERACT
#                                 If bfs finds path, walk to first step in path.
# planner: Depending on which task is deliberated forth, complete it.
#############################################################################################

class Status(Enum):
    RUNNING = "running"
    DONE = "done"
    FAILED = "failed"

OPPOSITE = {Action.UP: Action.DOWN, Action.DOWN: Action.UP,
            Action.LEFT: Action.RIGHT, Action.RIGHT: Action.LEFT}


HANDOVER_DEPOT = {
    "tomato_raw": Tile.TOMATO,
    "meat_raw": Tile.MEAT,
    "plate_empty": Tile.PLATE,
}

def item_name(item):
    if item is None:
        return None
    if isinstance(item, items.Plate):
        return "plate_" + plate_kind(item)
    if isinstance(item, items.Bread):
        return "bread"
    return type(item).__name__.lower() + "_" + item.state

def free_counters(state):
    free = []
    for pos in state.layout.station_position[Tile.COUNTER]:
        counter = state.station_at[pos]
        if not counter.occupied:
            free.append(pos)
    return free

def all_of(beliefs, tile):
    return beliefs.shared.reachable_of_type(beliefs.my_number, tile)

def can_reach(beliefs, pos):
    reachable_positions = beliefs.shared.reachable[beliefs.my_number]
    return pos in reachable_positions

def counters_with(beliefs, wanted):
    result = []
    for pos, item in beliefs.counters.items():
        has_wanted_item = item_name(item) in wanted

        if has_wanted_item and can_reach(beliefs, pos):
            result.append(pos)

    return result

def unused(beliefs, station_list):
    result = []
    for station_info in station_list:
        pos = station_info["pos"]
        is_free = not station_info["in_use"]

        if is_free and can_reach(beliefs, pos):
            result.append(pos)

    return result

def finished_with(beliefs, station_list, wanted):
    result = []
    for station_info in station_list:
        pos = station_info["pos"]
        is_finished = station_info["finished"]
        has_wanted_item = item_name(station_info["item"]) in wanted

        if is_finished and has_wanted_item and can_reach(beliefs, pos):
            result.append(pos)

    return result

def interaction_spots(layout, station_positions):
    spots = {}
    for station in station_positions:
        for direction in floor_is(layout, station):
            dr, dc = MOVES[direction]
            spot = (station[0] + dr, station[1] + dc)
            spots[spot] = OPPOSITE[direction]

    return spots

def advance(step, holding, wanted):
    if step == 0 and holding is not None:
        if wanted is None or item_name(holding) in wanted:
            step = 1
        else:
            return step, Status.FAILED

    elif step == 1 and holding is None:
        return step, Status.DONE
    
    return step, Status.RUNNING

def approach_and_interact(beliefs, station_positions):
    layout = beliefs.shared.layout
    spots = interaction_spots(layout, station_positions)
    blocked = set()

    if beliefs.other_pos is not None:
        blocked.add(beliefs.other_pos)

    path = bfs(layout, beliefs.my_pos, spots, blocked)

    if path is None:
        return Action.WAIT
    
    if path == []:
        if beliefs.my_facing == spots[beliefs.my_pos]:
            return Action.INTERACT
        return spots[beliefs.my_pos]
    return path[0]

def get_then_put(step, beliefs, wanted, sources, destinations):
    step, status = advance(step, beliefs.my_holding, wanted)

    if status != Status.RUNNING:
        return Action.WAIT, step, status

    if not destinations:
        return Action.WAIT, step, Status.FAILED

    if step == 0:
        targets = sources
    else:
        targets = destinations

    if not targets:
        return Action.WAIT, step, Status.FAILED
    
    return approach_and_interact(beliefs, targets), step, Status.RUNNING


def private_counters_with(beliefs, wanted):
    result = []

    for pos in counters_with(beliefs, wanted):

        if pos not in beliefs.shared.mutual_counters:
            result.append(pos)
    return result


# FOR EVERY CASE: 1. WHAT DO I GET? 2. WHERE DO I GET IT FROM? 3. WHERE TO GO WITH IT?
def planner(task, step, beliefs):
    match task:
        case "put_plate":
            wanted = ["plate_empty"]
            sources = all_of(beliefs, Tile.PLATE)
            destinations = beliefs.free_counters()
            return get_then_put(step, beliefs, wanted, sources, destinations)
        
        case "stash":
            return get_then_put(step, beliefs, None, [], beliefs.free_counters())


        case "trash":
            return get_then_put(step, beliefs, None, [], all_of(beliefs, Tile.TRASHCAN))


        case "serve":
            wanted = ["plate_" + dish for dish, count in beliefs.order_count.items() if count > 0]
            sources = counters_with(beliefs, wanted)
            destinations = all_of(beliefs, Tile.WINDOW)
            return get_then_put(step, beliefs, wanted, sources, destinations)
        
        case "give_way":

            r, c = beliefs.my_pos
            other_r, other_c = beliefs.other_pos

            best = None
            farthest_distance = -1

            for tile in beliefs.shared.floor_next_to(beliefs.my_pos):

                if tile == beliefs.other_pos:
                    continue

                distance = abs(tile[0] - other_r) + abs(tile[1]- other_c)
                if distance > farthest_distance:
                    farthest_distance = distance
                    best = tile

            if best is None:
                return Action.WAIT, step, Status.DONE

            direction = (best[0] - r, best[1]- c)

            for action, offset in MOVES.items():

                if offset == direction:
                    return action, step, Status.DONE

                

        case "blend_tomato":
            wanted = ["tomato_raw"]
            sources = all_of(beliefs, Tile.TOMATO) + counters_with(beliefs, wanted)
            destinations = unused(beliefs, beliefs.blenders)
            return get_then_put(step, beliefs, wanted, sources, destinations)
        
        case "cook_tomato":
            wanted = ["tomato_blended"]
            sources = finished_with(beliefs, beliefs.blenders, wanted) + counters_with(beliefs, wanted)
            destinations = unused(beliefs, beliefs.stoves)
            return get_then_put(step, beliefs, wanted, sources, destinations)

        case "plate_soup":
            wanted = ["tomato_cooked"]
            sources = finished_with(beliefs, beliefs.stoves, wanted) + counters_with(beliefs, wanted)
            destinations = counters_with(beliefs, ["plate_empty"])
            return get_then_put(step, beliefs, wanted, sources, destinations)

        case "plate_bread":
            wanted = ["bread"]
            sources = all_of(beliefs, Tile.BREAD) + counters_with(beliefs, wanted)
            destinations = counters_with(beliefs, ["plate_empty"])
            return get_then_put(step, beliefs, wanted, sources, destinations)

        case "cook_meat":
            wanted = ["meat_raw"]
            sources = all_of(beliefs, Tile.MEAT) + counters_with(beliefs, wanted)
            destinations = unused(beliefs, beliefs.stoves)
            return get_then_put(step, beliefs, wanted, sources, destinations)

        case "plate_meat":
            wanted = ["meat_cooked"]
            sources = finished_with(beliefs, beliefs.stoves, wanted) + counters_with(beliefs, wanted)
            destinations = counters_with(beliefs, ["plate_bread"])
            return get_then_put(step, beliefs, wanted, sources, destinations)
        
        case _ if task.startswith("take_"):
            item = task[len("take_"):]
            wanted = [item]

            sources = []
            for pos in counters_with(beliefs, wanted):

                if pos in beliefs.shared.mutual_counters:
                    sources.append(pos)

            destinations = []
            for pos in beliefs.free_counters():
                
                if pos not in beliefs.shared.mutual_counters:
                    destinations.append(pos)

            return get_then_put(step, beliefs, wanted, sources, destinations)

        case "handover":
            return get_then_put(step, beliefs, None, [], beliefs.free_mutual_counters())

        case _ if task.startswith("handover_"):
            item = task[len("handover_"):]
            wanted = [item]
            sources = private_counters_with(beliefs, wanted)
            sources += finished_with(beliefs, beliefs.blenders + beliefs.stoves, wanted)

            if item in HANDOVER_DEPOT:
                sources += all_of(beliefs, HANDOVER_DEPOT[item])
                
            destinations = beliefs.free_mutual_counters()
            return get_then_put(step, beliefs, wanted, sources, destinations)

        case _:
            raise ValueError(f"planner: unknown task {task!r}")