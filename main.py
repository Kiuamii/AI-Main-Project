from environment.layout import load_layout
from environment.state import new_game
from environment.render import render
from environment.game import step
from agent.player import Player, Dud

def main():
    state = new_game(load_layout("open"))
    agents = [Player(), Dud()]

    while True:
        print(render(state))
        actions = [agent.act(state) for agent in agents]
        step(state, actions)

if __name__ == "__main__":
    main()