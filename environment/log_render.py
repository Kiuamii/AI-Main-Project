import pygame
from environment.pygame_render import tile_size
from environment.orders import Hamburger, Soup

def create_order(order):
    order_surf = pygame.Surface((350, 100))
    if order is not None:
        if isinstance(order, Hamburger):
            order_surf.fill((186, 141, 19))
        elif isinstance(order, Soup):
            order_surf.fill((212, 6, 34))
        else:
            order_surf.fill((16, 230, 208))
    return order_surf

def blit_orders(state):
    all_orders = []
    new_order = None
    for order in state.orders.order:
        new_order = create_order(order)
        all_orders.append(new_order)
            
    return all_orders

def draw_orders(screen, state):
    order_window = pygame.Surface((400, tile_size * state.layout.height))
    order_window.fill((100, 25, 100))

    all_orders = blit_orders(state)

    for index, order in enumerate(all_orders):
        order_window.blit(order, (25,25 + 150*index))
    screen.blit(order_window, (state.layout.width * tile_size, 0))

def draw_log(state):
    print("hi")
