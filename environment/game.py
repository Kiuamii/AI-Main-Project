from environment.actions import MOVES, Action
from environment.layout import Tile


def progress(state, actions):
    event_log = []

    for chef, action in zip(state.chefs, actions):
        if action in MOVES:
            chef.facing = action

    move(state, actions, event_log)
    interact(state, actions, event_log)

    state.tick += 1
    return event_log


# moves the agents if the action is valid and stores everything that happend in event_log
def move(state, actions, event_log): 
    targets = []
    for chef, action in zip(state.chefs, actions):
        if action in MOVES:
            r, c = chef.pos
            dr, dc = MOVES[action]
            targets.append((r + dr, c + dc))
        else:
            targets.append(chef.pos)

    chefs_current_pos = [chefs.pos for chefs in state.chefs]

    for i, chef in enumerate(state.chefs):
        target = targets[i]
        if target == chef.pos:
            continue

        if i == 0:
            other_chef = 1
        else:
            other_chef = 0

        blocked_move = (state.layout.tile_at.get(target) is not Tile.FLOOR 
                        or chefs_current_pos[other_chef] == target 
                        or targets[other_chef] == target)

        if blocked_move:
            event_log.append((state.tick, chef.number, "blocked", None, actions[i].value))
        else:
            chef.pos = target
            event_log.append((state.tick, chef.number, "moved", None, actions[i].value))



# lets the agent interact with the envoiroment 

#  #----------------------------------#
#  | STATION | EMTY HAND |  WITH ITEM |
#  #----------------------------------#
#  | Deposit |  take()   |  nothing   |
#  #----------------------------------#
#  | Stove   |  take()   |  place()   |
#  #----------------------------------#
#  | Blender |  take()   |  place()   |
#  #----------------------------------#
#  | Window  |  nothing  |  place()   |
#  #----------------------------------#
#  | Trash   |  nothing  |  place()   |
#  #----------------------------------#
#  | counter |  take()   |  place()   |
#  #----------------------------------#
#
#


def interact(state, actions, event_log):

    for chef, action in zip(state.chefs, actions):

        if action != Action.INTERACT:
            continue 
   
        r, c = chef.pos
        dr, dc = MOVES[chef.facing]
        station = state.station_at.get((r + dr, c + dc))
        if station is None:
            continue

        if chef.holding is None:

            if hasattr(station, "take"):

                item = station.take()

                if item != None:
                    chef.holding = item
                    event_log.append((state.tick, chef.number, "picked", type(item).__name__, type(station).__name__))

                elif item is True:
                    event_log.append((state.tick, chef.number, "picked", None, type(station).__name__))
                    

                    
        else:

            if hasattr(station, "place"):

                placed = station.place(chef.holding)

                if placed != False:
                    event_log.append((state.tick, chef.number, "placed", type(chef.holding).__name__, type(station).__name__))
                    chef.holding = None

                elif placed is True:
                    event_log.append((state.tick, chef.number, "cant placed", type(chef.holding).__name__, type(station).__name__))

                    
            

                

            




           


    

