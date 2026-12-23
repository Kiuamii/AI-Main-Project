from collections import deque
from environment.actions import MOVES
from environment.layout import Tile

# 
def bfs(layout, start, goals, blocked=()):
    
    goals = set(goals)

    if start in goals:
        return []

    previous_tile = {}
    action_taken = {}
    previous_tile[start] = None
    action_taken[start] = None

    queue = deque()
    queue.append(start)

    while len(queue) > 0:
       
        current_tile = queue.popleft()
        current_row = current_tile[0]
        current_col = current_tile[1]

       
        for action, offset in MOVES.items():
            row_change = offset[0]
            col_change = offset[1]
            neighbour = (current_row + row_change, current_col + col_change)

            
            if neighbour in previous_tile:
                continue

            neighbour_tile = layout.tile_at.get(neighbour)
            if neighbour_tile != Tile.FLOOR:
                continue

            if neighbour in blocked:
                continue

            previous_tile[neighbour] = current_tile
            action_taken[neighbour] = action

            if neighbour in goals:
                path = rebuild_path(previous_tile, action_taken, neighbour)
                return path

            queue.append(neighbour)

    return None


def rebuild_path(previous_tile, action_taken, goal):

    actions = []
    current_tile = goal

    while previous_tile[current_tile] is not None:
        actions.append(action_taken[current_tile])
        current_tile = previous_tile[current_tile]

    actions.reverse()
    return actions