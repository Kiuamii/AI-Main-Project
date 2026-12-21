import pygame
from environment.layout import Tile
from environment.actions import MOVES, Action
from environment import stations
from environment.state import Chef
from environment import items

######################################################################
# VARIABLE DEFINITIONS:
# tile_size : Size of one tile is 128px, pixel art is drawn of 16x16 canvas.
# PICTURE_FILES : Contains all pixel art pngs that do NOT update during program.
# CHEF_FILES : Contains all pixel art pngs in direction chef is facing including
#              what the chef is holding at the moment.
# OVERLAY_FILES : Contains all pixel art pngs that will update during program.
# ON_COUNTER : Contains tiles that will be placed on a counter
#              (items/stations that do not take up full tile).
# FALLBACK_COLOR : If no pixel art png exists for tile, fallback to flat color.
######################################################################

tile_size = 128

PICTURE_FILES = {
    (Tile.FLOOR, "plain"): "assets/station/floor.png",
    (Tile.COUNTER, "plain"): "assets/station/counter.png",
    (Tile.COUNTER, "front"): "assets/station/counter_front.png",
    (Tile.STOVE, "plain"): "assets/station/stove.png",
    (Tile.STOVE, "front"): "assets/station/stove_front.png",
    (Tile.TOMATO, "plain"): "assets/station/tomato.png",
    (Tile.BREAD, "plain"): "assets/station/bread.png",
    (Tile.MEAT, "plain"): "assets/station/meat.png",
    (Tile.WINDOW, "plain"): "assets/station/window.png",
    (Tile.WINDOW, "front"): "assets/station/window_front.png",
    (Tile.PLATE, "plain"): "assets/station/plate.png",
    (Tile.PLATE, "front"): "assets/station/plate_front.png"
}

CHEF_FILES = {
    ################# BASE CHEFS ##########################
    (1, Action.UP, "nothing"): "assets/chef/base/chef1_up.png",
    (1, Action.DOWN, "nothing"): "assets/chef/base/chef1_down.png",
    (1, Action.LEFT, "nothing"): "assets/chef/base/chef1_left.png",
    (1, Action.RIGHT, "nothing"): "assets/chef/base/chef1_right.png",

    (2, Action.UP, "nothing"): "assets/chef/base/chef2_up.png",
    (2, Action.DOWN, "nothing"): "assets/chef/base/chef2_down.png",
    (2, Action.LEFT, "nothing"): "assets/chef/base/chef2_left.png",
    (2, Action.RIGHT, "nothing"): "assets/chef/base/chef2_right.png",

    ############# HOLDING ANYTHING, LOOKING UP (item hidden) ##############
    (1, Action.UP, "holding"): "assets/chef/holding/chef1_up_hold.png",
    (2, Action.UP, "holding"): "assets/chef/holding/chef2_up_hold.png",

    ############# HOLDING RAW TOMATO ##################################
    (1, Action.DOWN, "tomato_raw"): "assets/chef/holding/tomato/chef1_down_tomato.png",
    (1, Action.LEFT, "tomato_raw"): "assets/chef/holding/tomato/chef1_left_tomato.png",
    (1, Action.RIGHT, "tomato_raw"): "assets/chef/holding/tomato/chef1_right_tomato.png",
    (2, Action.DOWN, "tomato_raw"): "assets/chef/holding/tomato/chef2_down_tomato.png",
    (2, Action.LEFT, "tomato_raw"): "assets/chef/holding/tomato/chef2_left_tomato.png",
    (2, Action.RIGHT, "tomato_raw"): "assets/chef/holding/tomato/chef2_right_tomato.png",

    ############# HOLDING BREAD ##################################
    (1, Action.DOWN, "bread"): "assets/chef/holding/bread/chef1_down_bread.png",
    (1, Action.LEFT, "bread"): "assets/chef/holding/bread/chef1_left_bread.png",
    (1, Action.RIGHT, "bread"): "assets/chef/holding/bread/chef1_right_bread.png",
    (2, Action.DOWN, "bread"): "assets/chef/holding/bread/chef2_down_bread.png",
    (2, Action.LEFT, "bread"): "assets/chef/holding/bread/chef2_left_bread.png",
    (2, Action.RIGHT, "bread"): "assets/chef/holding/bread/chef2_right_bread.png",

    ############# HOLDING RAW MEAT ##################################
    (1, Action.DOWN, "meat_raw"): "assets/chef/holding/meat/chef1_down_meat.png",
    (1, Action.LEFT, "meat_raw"): "assets/chef/holding/meat/chef1_left_meat.png",
    (1, Action.RIGHT, "meat_raw"): "assets/chef/holding/meat/chef1_right_meat.png",
    (2, Action.DOWN, "meat_raw"): "assets/chef/holding/meat/chef2_down_meat.png",
    (2, Action.LEFT, "meat_raw"): "assets/chef/holding/meat/chef2_left_meat.png",
    (2, Action.RIGHT, "meat_raw"): "assets/chef/holding/meat/chef2_right_meat.png",

    ############# HOLDING EMPTY PLATE ##################################
    (1, Action.DOWN, "plate"): "assets/chef/holding/plate/chef1_down_plate.png",
    (1, Action.LEFT, "plate"): "assets/chef/holding/plate/chef1_left_plate.png",
    (1, Action.RIGHT, "plate"): "assets/chef/holding/plate/chef1_right_plate.png",
    (2, Action.DOWN, "plate"): "assets/chef/holding/plate/chef2_down_plate.png",
    (2, Action.LEFT, "plate"): "assets/chef/holding/plate/chef2_left_plate.png",
    (2, Action.RIGHT, "plate"): "assets/chef/holding/plate/chef2_right_plate.png",

    ############# HOLDING PLATED SOUP ##################################
    (1, Action.DOWN, "plate_soup"): "assets/chef/holding/plate_soup/chef1_down_plate_soup.png",
    (1, Action.LEFT, "plate_soup"): "assets/chef/holding/plate_soup/chef1_left_plate_soup.png",
    (1, Action.RIGHT, "plate_soup"): "assets/chef/holding/plate_soup/chef1_right_plate_soup.png",
    (2, Action.DOWN, "plate_soup"): "assets/chef/holding/plate_soup/chef2_down_plate_soup.png",
    (2, Action.LEFT, "plate_soup"): "assets/chef/holding/plate_soup/chef2_left_plate_soup.png",
    (2, Action.RIGHT, "plate_soup"): "assets/chef/holding/plate_soup/chef2_right_plate_soup.png",

    ############# HOLDING PLATED BREAD ##################################
    (1, Action.DOWN, "plate_bread"): "assets/chef/holding/plate_bread/chef1_down_plate_bread.png",
    (1, Action.LEFT, "plate_bread"): "assets/chef/holding/plate_bread/chef1_left_plate_bread.png",
    (1, Action.RIGHT, "plate_bread"): "assets/chef/holding/plate_bread/chef1_right_plate_bread.png",
    (2, Action.DOWN, "plate_bread"): "assets/chef/holding/plate_bread/chef2_down_plate_bread.png",
    (2, Action.LEFT, "plate_bread"): "assets/chef/holding/plate_bread/chef2_left_plate_bread.png",
    (2, Action.RIGHT, "plate_bread"): "assets/chef/holding/plate_bread/chef2_right_plate_bread.png",

    ############# HOLDING PLATED BURGER ##################################
    (1, Action.DOWN, "plate_burger"): "assets/chef/holding/plate_burger/chef1_down_plate_burger.png",
    (1, Action.LEFT, "plate_burger"): "assets/chef/holding/plate_burger/chef1_left_plate_burger.png",
    (1, Action.RIGHT, "plate_burger"): "assets/chef/holding/plate_burger/chef1_right_plate_burger.png",
    (2, Action.DOWN, "plate_burger"): "assets/chef/holding/plate_burger/chef2_down_plate_burger.png",
    (2, Action.LEFT, "plate_burger"): "assets/chef/holding/plate_burger/chef2_left_plate_burger.png",
    (2, Action.RIGHT, "plate_burger"): "assets/chef/holding/plate_burger/chef2_right_plate_burger.png"
}


OVERLAY_FILES = {
    (Tile.BLENDER, "full"): "assets/station/blender_full.png",
    (Tile.BLENDER, "empty"): "assets/station/blender_empty.png",
}

ITEM_FILES = {
    "tomato_raw": "assets/item/tomato_raw.png",
    "tomato_blended": "assets/item/tomato_blended.png",
    "tomato_cooked": "assets/item/tomato_cooked.png",
    "tomato_uncooked": "assets/item/tomato_uncooked.png",
    "meat_raw": "assets/item/meat_raw.png",
    "meat_cooked": "assets/item/meat_cooked.png",
    "meat_uncooked": "assets/item/meat_uncooked.png",
    "bread": "assets/item/bread.png",
    "plate": "assets/item/plate.png",
    "plate_soup": "assets/item/plate_soup.png",
    "plate_bread": "assets/item/plate_bread.png",
    "plate_burger": "assets/item/plate_burger.png",
}

ON_COUNTER = {Tile.BLENDER}

ITEMS_SHOWN_ON = (stations.WorkCounter, stations.Stove)

FALLBACK_COLOR = {
    Tile.FLOOR:    (117, 96, 69),
    Tile.COUNTER:  (61, 60, 58),
    Tile.TOMATO:   (199, 20, 38),
    Tile.MEAT:     (99, 24, 11),
    Tile.BREAD:    (163, 84, 15),
    Tile.WINDOW:   (72, 134, 219),
    Tile.BLENDER:  (128, 157, 196),
    Tile.PLATE:    (225, 237, 252),
    Tile.TRASHCAN: (34, 35, 36),
    Tile.STOVE:    (69, 71, 74),
}

######################################################################
# FUNCTION DEFINITIONS:
# floor_is : Some counter tiles should have visible legs from an above perspective.
#            The function checks every tile in MOVES directions, UP, DOWN, LEFT, RIGHT,
#            and stores the directions where each tile has FLOOR around it. If there is
#            FLOOR below a counter, counter should be in "front" style.
# load_pictures : Takes pixel art pngs, loads and scales them to correct tile size.
#                 Processed pictures are placed into a new dictionary where the keys are
#                 the same as in the input dictionary and values are the original
#                 pngs properly scaled.
# load_chefs : Same as load_pictures for chef images        
# load_kitchen : Decides which style of tile to load depending on tiles around it and
#                if it stands of a counter or not.
# station_status : Reads the status of stations that update during runtime and decides
#                  which style of tile to use.
# draw : Draws every tile in the following order:
#        1. Tiles that do not change during runtime.
#        2. Stations that update during runtime, e.g. Blender, stove.
#        3. Interactable items.
#        4. Chefs, the chef that stands on the higher row should be drawn first
######################################################################

def floor_is(layout, pos):
    floor_around = []
    for direction, offset in MOVES.items():
        dr = offset[0]
        dc = offset[1]
        neighbor = (dr + pos[0], dc + pos[1])
        if (layout.tile_at.get(neighbor) == Tile.FLOOR):
            floor_around.append(direction)
    return floor_around


def load_pictures(files):
    pictures = {}
    for key, filename in files.items():
        image = pygame.image.load(filename).convert_alpha()
        image = pygame.transform.scale(image, (tile_size, tile_size))
        pictures[key] = image
    return pictures

def load_chefs(files):
    chef_pictures = {}
    for key, filename in files.items():
        image = pygame.image.load(filename).convert_alpha()
        image = pygame.transform.scale(image, (tile_size, 2*tile_size))
        chef_pictures[key] = image
    return chef_pictures

def load_kitchen(layout):

    pictures = load_pictures(PICTURE_FILES)
    overlays = load_pictures(OVERLAY_FILES)
    item_pictures = load_pictures(ITEM_FILES)
    chef_pictures = load_chefs(CHEF_FILES)

    picture_at = {}
    for (r, c), tile in layout.tile_at.items():
        if tile == Tile.FLOOR:
            style = "plain"
        else:
            floor_around = floor_is(layout, (r,c))
            if Action.DOWN in floor_around or (r == (layout.height - 1)):
                style = "front"
            else:
                style = "plain"

        if tile in ON_COUNTER:
            base = Tile.COUNTER
        else:
            base = tile

        picture = pictures.get((base, style))
        if picture is None:
            picture = pictures.get((base, "plain"))
        if picture is not None:
            picture_at[(r,c)] = picture

    return picture_at, overlays, chef_pictures, item_pictures

def station_status(station):
    if isinstance(station, stations.Blender):
        if station.holding or station.in_use or station.finished:
            return "full"
        else:
            return "empty"

def holding_status(chef):
    if chef.holding is None:
        return "nothing"
    return item_name(chef.holding)

def plate_name(plate):
    kinds = {type(item) for item in plate.holding}
    if items.Tomato in kinds:
        return "plate_soup"
    if items.Meat in kinds:
        return "plate_burger"
    if items.Bread in kinds:
        return "plate_bread"
    return "plate"

def station_item_name(station):
    item = station.holding[0]
    if isinstance(station, stations.Stove) and station.in_use and not station.finished:
        return type(item).__name__.lower() + "_uncooked"
    return item_name(item)

def item_name(item):
    if item is None:
        return None
    if isinstance(item, items.Plate):
        return plate_name(item)
    name = type(item).__name__.lower()
    state = getattr(item, "state", None)
    if state is None:
        return name
    return f"{name}_{state}"

def draw(screen, state, picture_at, overlays, chef_pictures, item_pictures):

    for (r,c), tile in state.layout.tile_at.items():
        tile_pos = [c*tile_size, r*tile_size, tile_size, tile_size]
        if (r,c) in picture_at:
            screen.blit(picture_at[(r,c)], tile_pos)
        else:
            pygame.draw.rect(screen, FALLBACK_COLOR.get(tile), tile_pos)

    for (r,c), station in state.station_at.items():
        tile = state.layout.tile_at[(r,c)]
        picture = overlays.get((tile, station_status(station)))
        if picture is not None:
            screen.blit(picture, (c*tile_size, r*tile_size))

    for (r,c), station in state.station_at.items():
        if isinstance(station, ITEMS_SHOWN_ON) and station.holding:
            picture = item_pictures.get(station_item_name(station))
            if picture is None:
                picture = item_pictures.get(item_name(station.holding[0]))
            if picture is not None:
                screen.blit(picture, (c*tile_size, r*tile_size))

    for row in range(state.layout.height):
        for chef in state.chefs:
            r, c = chef.pos
            if r == row:
                what_holding = holding_status(chef)
                picture = chef_pictures.get((chef.number, chef.facing, what_holding))
                if picture is None:
                    picture = chef_pictures.get((chef.number, chef.facing, "holding"))
                if picture is None:
                    picture = chef_pictures.get((chef.number, chef.facing, "nothing"))

                if picture is not None:
                    screen.blit(picture, (c*tile_size, (r - 1)*tile_size))