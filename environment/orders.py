import random

ORDERCOUNT = 20     # the amount of order in list
ORDERTIME = 50      # how long a order is valid


class Hamburger:

    def __init__(self):
        self.name = "hamburger"
        self.time_remain = ORDERTIME

class Soup:

    def __init__(self):
        self.name = "soup"
        self.time_remain = ORDERTIME


class Order:

    def __init__(self):

        self.order = []         # the live order
        self.completed = []     # list of completed
        self.refrence  = []     # the list where it reads orders and add to the order. 
        self.counter = 0        # where in the ref the order is cuurent at 

    def generate(self, seed):

        random.seed(seed)

        for i in range(ORDERCOUNT):
            self.refrence.append(random.choice([Hamburger,Soup])())
                