from environment.layout import load_layout
from environment.state import new_game
from environment.pygame_render import draw, tile_size
from environment.game import step
from agent.player import Player, Dud
import pygame

def main():

    pygame.init()

    state = new_game(load_layout("open"))

    screen = pygame.display.set_mode((layout.width * tile_size, layout.height * tile_size))

    layout = state.layout
    chefs = state.chefs
    agents = [Player(), Dud()]

    clock = pygame.time.Clock()
    running = True
    player_pos = pygame.Vector2(0,0)

    while running:

        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False

        actions = [agent.act(state) for agent in agents]
        step(state, actions)

        draw(screen, state)

        pygame.display.flip() #Actually renders stuff

        clock.tick(60) #60 fps

    pygame.quit()

if __name__ == "__main__":
    main()


