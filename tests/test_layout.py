import pytest
from environment.layout import load_layout, Tile

MAPS = ["open", "split"]   # change to the names of the map files you have

def test_size_is_7x7():
    layout = load_layout("open")
    assert (layout.height, layout.width) == (7, 7)

def test_both_spawns_found():
    layout = load_layout("open")
    assert set(layout.spawn) == {1, 2}

def test_unknown_map_character_is_rejected():
    with pytest.raises(ValueError):
        Tile("X")