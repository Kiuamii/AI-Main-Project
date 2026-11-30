from environment import items, stations

def run_station(station, ticks):
    """Call update() the given number of ticks."""
    for _ in range(ticks):
        station.update()


def describe(plate):
    """Return a readable list of what is on a plate."""
    parts = []
    for ing in plate.holding:
        state = getattr(ing, "state", None)
        name = type(ing).__name__
        parts.append(f"{name} ({state})" if state else name)
    return parts


# --- Plate 1: tomato (blend -> cook -> plate) ---
tomato = items.Tomato()
blender = stations.Blender()
stove = stations.Stove()
plate1 = items.Plate()

assert blender.blend(tomato)
run_station(blender, 3)               # blender timer = 3 ticks
tomato = blender.take()
print("Tomato after blender:", tomato.state)

assert stove.cook(tomato)
run_station(stove, 5)                 # stove timer = 5 ticks
tomato = stove.take()
print("Tomato after stove:  ", tomato.state)

assert plate1.plate_ingredient(tomato)


# --- Meat: cook it ---
meat = items.Meat()
assert stove.cook(meat)
run_station(stove, 5)
meat = stove.take()
print("Meat after stove:    ", meat.state)


# --- Plate 2: bread first, then the cooked meat ---
plate2 = items.Plate()
assert plate2.plate_ingredient(items.Bread())
assert plate2.plate_ingredient(meat)


# --- Results ---
print()
print("Plate 1 contents:", describe(plate1))
print("Plate 2 contents:", describe(plate2))