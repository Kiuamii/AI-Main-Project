import pytest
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
def test_tomato_goes_through_blender_and_stove():
    tomato = items.Tomato()
    blender = stations.Blender()
    stove = stations.Stove()

    assert blender.place(tomato)
    run_station(blender, stations.BLENDTIME)
    tomato = blender.take()
    assert tomato.state == "blended"

    assert stove.place(tomato)
    run_station(stove, stations.COOKTIME)
    tomato = stove.take()
    assert tomato.state == "cooked"

    assert items.Plate().plate_ingredient(tomato)


# --- Meat: cook it ---
def test_stove_cooks_meat():
    stove = stations.Stove()
    assert stove.place(items.Meat())
    run_station(stove, stations.COOKTIME)
    assert stove.take().state == "cooked"


# --- Plate 2: bread first, then the cooked meat ---
def test_burger_is_bread_then_meat():
    stove = stations.Stove()
    stove.place(items.Meat())
    run_station(stove, stations.COOKTIME)

    plate = items.Plate()
    assert plate.plate_ingredient(items.Bread())
    assert plate.plate_ingredient(stove.take())
    assert describe(plate) == ["Bread", "Meat (cooked)"]