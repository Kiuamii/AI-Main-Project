import pygame
from environment.pygame_render import tile_size
from environment.orders import Hamburger, Soup, Order
from environment.pygame_render import item_name
from agent.player import Player

def create_order(order, item_pictures, font):
    burger_img = pygame.transform.scale(item_pictures.get("plate_burger"), (64, 64))
    soup_img = pygame.transform.scale(item_pictures.get("plate_soup"), (64, 64))

    order_surf = pygame.Surface((160, 96))
    if order is not None:
        if isinstance(order, Hamburger):
            order_surf.fill((186, 141, 19))
            order_surf.blit(burger_img, (5,5))
        elif isinstance(order, Soup):
            order_surf.fill((212, 6, 34))
            order_surf.blit(soup_img, (5,-10))
        else:
            order_surf.fill((16, 230, 208))
    text = font.render(f"{(order.time_remain//4)}", False, (255, 255, 255))
    order_surf.blit(text, (60, 30))
    return order_surf

def collect_orders(state, item_pictures, font):
    all_orders = []
    for order in state.orders.order:
        new_order = create_order(order, item_pictures, font)
        all_orders.append(new_order)
            
    return all_orders

def create_chef(chef, agent, font):
    agent_surf = pygame.Surface((528, 200))
    if chef.number == 1:
        agent_surf.fill((129, 194, 227))
    else:
        agent_surf.fill((230, 142, 180))

    chef_number_text = font.render(f"Chef {chef.number}: {agent.strategy}", False, (255, 255, 255))

    if agent.task is not None:
        task_text = font.render(f"Task: {agent.task}", False, (255,255,255))
    else:
        task_text = font.render(f"Task: choosing...", False, (255, 255, 255))

    holding_text = font.render(f"Holding: {item_name(chef.holding)}", False, (255,255,255))

    if not isinstance(agent, Player):
        blocked_text = font.render(f"Blocked: {agent.beliefs.blocked_ticks}", False, (255,255,255))
        agent_surf.blit(blocked_text, (10, 130))

    agent_surf.blit(chef_number_text, (10, 10))
    agent_surf.blit(task_text, (10, 50))
    agent_surf.blit(holding_text, (10, 90))

    return agent_surf

def collect_chefs(state, font, agents):
    chef_boxes = []
    for chef, agent in zip(state.chefs, agents):
        chef_boxes.append(create_chef(chef, agent, font))
    return chef_boxes


def draw_log(screen, state, item_pictures, font, agents):
    log_window = pygame.Surface((576, tile_size * state.layout.height))
    log_window.fill((46, 11, 24))

    all_orders = collect_orders(state, item_pictures, font)
    chef_boxes = collect_chefs(state, font, agents)

    for index, order in enumerate(all_orders):
        if index < 3:
            log_window.blit(order, (25 + 185*index, 25))
        else:
            log_window.blit(order, (25 + 185*(index % 3), 150))

    for index, box in enumerate(chef_boxes):
        log_window.blit(box, (25, 270 + 225 * index))

    expired_text = font.render(f"Expired orders: {state.orders.expired}", False, (255,255,255))
    log_window.blit(expired_text, (25, 750))

    served_text = font.render(f"Served orders: {len(state.orders.completed)}", False, (255,255,255))
    log_window.blit(served_text, (25, 800))

    screen.blit(log_window, (state.layout.width * tile_size, 0))

#def draw_log(state):
 #   print("hi")
