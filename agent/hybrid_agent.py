import random

from agent.beliefs import ChefBeliefs
from agent.desires import ChefDesire
from agent.planner import planner, Status
from agent.utility import score_all_tasks, WEIGHTS
from environment.actions import Action


class HybridAgent:

    def __init__(self, shared, number, strategy="utility"):
        self.number = number
        self.shared = shared
        self.strategy = strategy
        self.beliefs = ChefBeliefs(shared, number)
        self.desire = ChefDesire(self.beliefs)
        self.task = None
        self.step = 0
        self.scores = {}

   
    def drop_task(self):
        self.task = None
        self.step = 0
        self.shared.release(self.number)

    # pick the BEST possible task 
    def choose_task(self):
        options = self.desire.update()
        if len(options) == 0:
            return
        
        self.scores = score_all_tasks(self.beliefs, options, WEIGHTS)

        if self.strategy == "utility":
            self.task = max(self.scores, key=self.scores.get)
        elif self.strategy == "priority":
            self.task = options[0]
        elif self.strategy == "random":
            self.task = random.choice(options)
        print(f"Strategy {self.strategy}: Chef {self.number}: {self.task}", {t: round(s, 2) for t, s in self.scores.items()})

        self.step = 0
        self.shared.claim(self.number, self.task, None)

    def act(self, state):
        self.beliefs.update(state)

        # stuck in the other chef's way -> give up the task so desires can say "idle"
        if self.task is not None and self.beliefs.blocked_ticks >= 2:
            if "give_way" in self.desire.update():
                self.drop_task()

        if self.task is None:
            self.choose_task()

        if self.task is None:
            action = Action.WAIT
        else:
            action, self.step, status = planner(self.task, self.step, self.beliefs)
            if status == Status.DONE or status == Status.FAILED:
                self.drop_task()

        if self.number > self.beliefs.other_number and self.beliefs.is_stuck(action):
            action = Action.WAIT

#       bug testifng 
        if self.beliefs.blocked_ticks is not 0:
            print(f"Tick {state.tick} | Chef {self.number}: pos={self.beliefs.my_pos} blocked={self.beliefs.blocked_ticks}")
        self.beliefs.remember_action(action,self.task is not None)
        return action