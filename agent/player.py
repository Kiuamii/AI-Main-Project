import sys
from environment.actions import Action

KEYS = {"w": Action.UP, "s": Action.DOWN, "a": Action.LEFT,
        "d": Action.RIGHT, "e": Action.INTERACT}

class Player:

    def act(self, state):
        key = input()
        key = key.strip()
        if key == "q":
            sys.exit()
        else:
            return KEYS.get(key, Action.WAIT)

class Dud:
    def act(self, state):
        return Action.WAIT