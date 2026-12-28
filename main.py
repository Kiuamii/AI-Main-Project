from environment.layout import load_layout
from environment.state import new_game
from environment.pygame_render import draw, tile_size, load_kitchen
from environment.log_render import draw_log
from environment.game import progress
from environment.actions import Action, MOVES
from agent.player import Player, Dud
from agent.beliefs import SharedBeliefs
from agent.hybrid_agent import HybridAgent
from agent.utility import score_all_tasks, WEIGHTS
import pygame

PYGAME_KEYS = {
    pygame.K_w: Action.UP,
    pygame.K_a: Action.LEFT,
    pygame.K_d: Action.RIGHT,
    pygame.K_s: Action.DOWN,
    pygame.K_e: Action.INTERACT
}
TICK_EVENT = pygame.USEREVENT   # A custom event for ticks
TICK_MS = 250             # length of every tick is ms

def main():

    pygame.init()

    state = new_game(load_layout("open"))
    shared_beliefs = SharedBeliefs(state.layout)
    paused = False

# Screen opens window on computer that is the size of the amount of tiles (200px per tile)
    screen = pygame.display.set_mode(((state.layout.width * tile_size) + 576, state.layout.height * tile_size))
    agents = [HybridAgent(shared_beliefs, 1, "utility"), HybridAgent(shared_beliefs, 2, "utility")]
    picture_at, overlays, chef_pictures, item_pictures = load_kitchen(state.layout)
    header_font = pygame.font.Font("assets/fonts/PixelifySans-VariableFont_wght.ttf", 80)
    font = pygame.font.Font("assets/fonts/PixelifySans-VariableFont_wght.ttf", 36)

# Pygame clock takes care of framerate, uses clock.tick(), is NOT the same as game logic tick
    clock = pygame.time.Clock()
    running = True

    pygame.time.set_timer(TICK_EVENT, TICK_MS)   # start the game tick timer once                 # chef 1's action for the next tick


# 
    while running:

        events = pygame.event.get() # Pygame event is not the same as ingame event, pygame version of interrupt
        for event in events:
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN: # FOR PLAYER(), NOT FOR AI
                action = PYGAME_KEYS.get(event.key)
                if event.key == pygame.K_ESCAPE:
                    paused = not paused

            elif event.type == TICK_EVENT:
                if paused is False:
                    actions = [agents[0].act(state), agents[1].act(state)]
                    progress(state, actions)

            

        draw(screen, state, picture_at, overlays, chef_pictures, item_pictures, paused, font, header_font)
        draw_log(screen, state, item_pictures, font, agents)

        pygame.display.flip() #Actually renders stuff
        clock.tick(24) #24 fps

    pygame.quit()

if __name__ == "__main__":
    main()


