from environment.actions import Action

class Player:

    def __init__(self, key_table):
        self.task = None
        self.scores = {}
        self.key_table = key_table
        self.next_action = Action.WAIT
        self.strategy = "Human"
        self.beliefs = None

    def key_press(self, key):
        if self.key_table.get(key) is not None:
            self.next_action = self.key_table.get(key)

    def act(self, state):
        action = self.next_action
        self.next_action = Action.WAIT
        return action