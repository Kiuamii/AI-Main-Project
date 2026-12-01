def render(state): # TAR EMOT GAMESTATE
    layout = state.layout
    chefs = state.chefs
    grid = [[" "]*layout.width for _ in range(layout.height)]

    for (r,c), tile in layout.tile_at.items():
        grid[r][c] = tile.value

    for chef in chefs:
        r, c = chef.pos
        grid[r][c] = str(chef.number)

    lines = ["".join(row) for row in grid]

    return "\n".join(lines)

if __name__ == "__main__":
    from environment.layout import load_layout
    from environment.state import new_game
    print(render(new_game(load_layout("open"))))