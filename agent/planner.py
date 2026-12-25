from environment.layout import Tile, floor_is
from environment.actions import Action, MOVES
from shared.pathfinding import bfs

# actions = ("put_plate", "stash", "handover", "trash", "serve", 
#           "idle/step_aside", "blend_tomato", "cook_tomato", 
#           "plate_soup", "plate_bread", "cook_meat", "plate_meat") 
# TEMP for me to know what tasks exist"

############### FUNCTIONS DEFINITIONS #######################################################
# free_counters (helper): Looks for all counters that are unoccupied and puts them in a list.
# interactions_spots (helper): Looks for where chef has to stand to interact with a desired station 
#                               and what direction the chef must face to be able to interact with it.
# advance_after_num_steps (helper): Returns a finished flag that is only true if chef finished entire task.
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

def free_counters(state):
    free = []
    for pos in state.layout.station_position[Tile.COUNTER]:
        counter = state.station_at[pos]
        if not counter.occupied:
            free.append(pos)
    return free

OPPOSITE = {Action.UP: Action.DOWN, Action.DOWN: Action.UP,
            Action.LEFT: Action.RIGHT, Action.RIGHT: Action.LEFT}

def interaction_spots(layout, station_positions):
    spots = {}
    for station in station_positions:
        for direction in floor_is(layout, station):
            dr, dc = MOVES[direction]
            spot = (station[0] + dr, station[1] + dc)
            spots[spot] = OPPOSITE[direction]
    return spots

def advance(step, num_steps, action):
    if action == Action.INTERACT:
        step += 1
    finished = (step == num_steps)
    return step, finished

def approach_and_interact(state, chef, station_positions):
    spots = interaction_spots(state.layout, station_positions)  
    blocked = set()
    for other in state.chefs:
        if other is not chef:
            blocked.add(other.pos)    

    path = bfs(state.layout, chef.pos, spots, blocked)

    if path is None:
         return None
    elif path == []:
        interact_dir = spots[chef.pos]
        if chef.facing == interact_dir:
            return Action.INTERACT
        return interact_dir
    return path[0]



def planner(task, step, state, chef):
    match task:
        case "put_plate":
# STEPS: 0: Navigate to and interact with plate depot, 1: Navigate to and interact with free counterspace.
            if step == 0:
                targets = state.layout.station_position[Tile.PLATE]
            else:
                targets = free_counters(state)

            action = approach_and_interact(state, chef, targets)
            step, finished = advance(step, 2, action)

            return action, step, finished
        
        case "stash":
# STEPS: 0: Navigate to and interact with free counterspace.
            targets = free_counters(state)
            action = approach_and_interact(state, chef, targets)
            step, finished = advance(step, 1, action)

            return action, step, finished

#        case "handover":
            #PUT ITEM ON FREE MUTUALLY ACCESSIBLE COUNTERSPACE (Do later)

        case "trash":
# STEPS: 0: Navigate to and interact with trashcan.
            targets = state.layout.station_position[Tile.TRASHCAN]
            action = approach_and_interact(state, chef, targets)
            step, finished = advance(step, 1, action)

            return action, step, finished


        case "serve":
#STEPS: 0: Navigate to and interact with serving window.
            targets = state.layout.station_position[Tile.WINDOW]
            action = approach_and_interact(state, chef, targets)
            step, finished = advance(step, 1, action)

            return action, step, finished
        
 #       case "idle":
            # MOVES WHEN IN WAY OF OTHER CHEF AND IT HAS NOTHING ELSE TO DO?

        case "blend_tomato":
# STEPS: 0: Navigate to and interact with tomato depot OR, 1: Navigate to and interact with free counterspace.
            if step == 0 and :
                targets = state.layout.station_position[Tile.TOMATO]
            else:
                targets = free_counters(state)

            action = approach_and_interact(state, chef, targets)
            step, finished = advance(step, 2, action)

            return action, step, finished
        
 #       case "cook_tomato":


#        case "plate_soup":

 #       case "plate_bread":

#        case "cook_meat":

 #       case "plate_meat":