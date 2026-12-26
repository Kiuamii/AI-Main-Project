import pygame
from environment.pygame_render import tile_size
from environment.orders import Hamburger, Soup

def create_order(order, item_pictures):
    burger_img = item_pictures.get("plate_burger")
    soup_img = item_pictures.get("plate_soup")

    order_surf = pygame.Surface((350, 100))
    if order is not None:
        if isinstance(order, Hamburger):
            order_surf.fill((186, 141, 19))
            order_surf.blit(burger_img, (0,0))
        elif isinstance(order, Soup):
            order_surf.fill((212, 6, 34))
            order_surf.blit(soup_img, (0,-10))
        else:
            order_surf.fill((16, 230, 208))
    return order_surf

def collect_orders(state, item_pictures):
    all_orders = []
    for order in state.orders.order:
        new_order = create_order(order, item_pictures)
        all_orders.append(new_order)
            
    return all_orders

def create_chef(chef):
    agent_surf = pygame.Surface((225, 300))
    if chef.number == 1:
        agent_surf.fill((129, 194, 227))
    else:
        agent_surf.fill((230, 142, 180))
    return agent_surf

def collect_chefs(state, chef):
    all_chefs = []
    for chef in state.chefs:
        chef = create_chef(chef)
        all_chefs.append(chef)
    return all_chefs


def draw_log(screen, state, chef, item_pictures):
    log_window = pygame.Surface((500, tile_size * state.layout.height))
    log_window.fill((46, 11, 24))

    all_orders = collect_orders(state, item_pictures)
    all_agents = collect_chefs(state, chef)

    for index, order in enumerate(all_orders):
        log_window.blit(order, (25,25 + 125*index))

    for index, agent in enumerate(all_agents):
        log_window.blit(agent, (25 + 230 * index, state.layout.height * tile_size - 325))
    screen.blit(log_window, (state.layout.width * tile_size, 0))

#def draw_log(state):
 #   print("hi")
