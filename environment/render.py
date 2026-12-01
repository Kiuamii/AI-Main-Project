def render(state): # TAR EMOT GAMESTATE
    layout = state.layout
    grid = [[" "]*layout.width for _ in range(layout.height)]

    for (r,c), tile in layout.tile_at.items():
        grid[r][c] = tile.value
    
    # OVERWRITEA CHef på grid

#varje row ska vara en string so de printas consecutively

#EXTRA? lägg till extra print statements om man vill ha mer info
#som holding något eller vad som man har lagt ned?