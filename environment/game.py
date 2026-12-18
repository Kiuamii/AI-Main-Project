from environment.actions import MOVES
from environment.layout import Tile


def step(state, actions):
    events = []

    for chef, action in zip(state.chefs, actions):
        if action in MOVES:
            chef.facing = action

    move(state, actions, events)

    state.tick += 1
    return events

def move(state, actions, events):
    targets = []
    for chef, action in zip(state.chefs, actions):
        if action in MOVES:
            r, c = chef.pos
            dr, dc = MOVES(action)
            targets.append((r + dr, c + dc))
        else:
            targets.append(chef.pos)

    chefs_current_pos = [chefs.pos for chefs in state.chefs]

    for i, chef in enumerate(state.chefs):
        target = targets[i]
        if targets[chef] == chef.pos:
            continue

        if i == 0:
            other_chef = 1
        else:
            other_chef = 0

        blocked_move = (state.layout.tile_at.get(target) is not Tile.FLOOR 
                        or chefs_current_pos[other_chef] == target[i] 
                        or target[other_chef] == target[i])

        if blocked_move:
            events.append("nuh uh", chef.number)
        else:
            chef.pos = target

