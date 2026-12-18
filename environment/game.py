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

    chefs_current_pos = 
