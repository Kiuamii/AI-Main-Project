from agent.beliefs import ChefBeliefs
from agent.planner import planner, Status
from environment.actions import Action

class HybridAgent:
    def __init__(self, shared, number):
        self.number = number
        self.task = None
        self.step = 0
        self.beliefs = ChefBeliefs(shared, number)
        self.tasks = ["cook_meat", "put_plate", "plate_bread", "plate_meat", "serve", "blend_tomato", "cook_tomato", "put_plate", "plate_soup", "serve"]
        self.current_task = 0

    def act(self, state):
        self.beliefs.update(state)
        if self.current_task >= len(self.tasks):
            action = Action.WAIT
        else:
            action, self.step, status = planner(self.tasks[self.current_task], self.step, self.beliefs)
            if status == Status.DONE:
                self.current_task += 1
                self.step = 0
            self.beliefs.remember_action(action)
        return action