import pygame
from environment.pygame_render import tile_size
from environment.orders import Hamburger, Soup, Order
from environment.pygame_render import item_name
from agent.player import Player

LOG_FILES = {
    "log_board": "assets/log/log_board.png",
    "log_order": "assets/log/log_order.png",
    "log_chef1": "assets/log/log_chef1.png",
    "log_chef2": "assets/log/log_chef2.png"
}

def load_log_pictures(files):
    log_pictures = {}
    for key, filename in files.items():
        image = pygame.image.load(filename).convert_alpha()
        image = pygame.transform.scale(image, (image.get_width()*8, image.get_height()*8))
        log_pictures[key] = image
    return log_pictures

def create_order(order, item_pictures, font, log_pictures):
    burger_img = pygame.transform.scale(item_pictures.get("plate_burger"), (64, 64))
    soup_img = pygame.transform.scale(item_pictures.get("plate_soup"), (64, 64))

    order_surf = pygame.Surface((144, 96), pygame.SRCALPHA)
    order_surf.blit(log_pictures.get("log_order"), (0,0))
    if order is not None:
        if isinstance(order, Hamburger):
            order_surf.blit(burger_img, (5,25))
        elif isinstance(order, Soup):
            order_surf.blit(soup_img, (5,15))
        else:
            order_surf.fill((16, 230, 208))
    text = font.render(f"{(order.time_remain//4)}", False, (58, 48, 115))
    order_surf.blit(text, (75, 25))
    return order_surf

def collect_orders(state, item_pictures, font, log_pictures):
    all_orders = []
    for order in state.orders.order:
        new_order = create_order(order, item_pictures, font, log_pictures)
        all_orders.append(new_order)
            
    return all_orders

def create_chef(chef, agent, font, log_pictures):
    agent_surf = pygame.Surface((480, 200), pygame.SRCALPHA)
    if chef.number == 1:
        agent_surf.blit(log_pictures.get("log_chef1"), (0,0))
    else:
        agent_surf.blit(log_pictures.get("log_chef2"), (0,0))

    chef_number_text = font.render(f"Chef {chef.number}: {agent.strategy}", False, (58, 48, 115))

    if agent.task is not None:
        task_text = font.render(f"Task: {agent.task}", False, (58, 48, 115))
    else:
        task_text = font.render(f"Task: choosing...", False, (58, 48, 115))

    holding_text = font.render(f"Holding: {item_name(chef.holding)}", False, (58, 48, 115))

    if not isinstance(agent, Player):
        blocked_text = font.render(f"Blocked: {agent.beliefs.blocked_ticks}", False, (58, 48, 115))
        agent_surf.blit(blocked_text, (10, 130))

    agent_surf.blit(chef_number_text, (10, 10))
    agent_surf.blit(task_text, (10, 50))
    agent_surf.blit(holding_text, (10, 90))

    return agent_surf

def collect_chefs(state, font, agents, log_pictures):
    chef_boxes = []
    for chef, agent in zip(state.chefs, agents):
        chef_boxes.append(create_chef(chef, agent, font, log_pictures))
    return chef_boxes


def draw_log(screen, state, item_pictures, font, agents, log_pictures, subh_font):
    log_board = log_pictures.get("log_board")
    log_window = pygame.Surface((576, tile_size * state.layout.height))
    log_window.blit(log_board, (0,0))

    all_orders = collect_orders(state, item_pictures, font, log_pictures)
    chef_boxes = collect_chefs(state, font, agents, log_pictures)

    for index, order in enumerate(all_orders):
        if index < 3:
            log_window.blit(order, (40 + 175*index, 40))
        else:
            log_window.blit(order, (40 + 175*(index % 3), 150))

    for index, box in enumerate(chef_boxes):
        log_window.blit(box, (40, 270 + 225 * index))

    expired_text_shadow = subh_font.render(f"Expired orders: {state.orders.expired}", False, (56, 5, 20))
    expired_text = subh_font.render(f"Expired orders: {state.orders.expired}", False, (250, 183, 135))
    log_window.blit(expired_text_shadow, (60, 725))
    log_window.blit(expired_text, (56, 721))

    served_text_shadow = subh_font.render(f"Served orders: {len(state.orders.completed)}", False, (56, 5, 20))
    served_text = subh_font.render(f"Served orders: {len(state.orders.completed)}", False, (250, 183, 135))
    log_window.blit(served_text_shadow, (60, 775))
    log_window.blit(served_text, (56, 771))

    screen.blit(log_window, (state.layout.width * tile_size, 0))

#def draw_log(state):
 #   print("hi")
