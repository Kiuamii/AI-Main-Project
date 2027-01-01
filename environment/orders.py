import random

ORDERCOUNT = 20     # the amount of order in list
ORDERTIME = 125    # how long a order is valid (31.25 sec)(250ms ticks)

WAITEXPECTED = 30   # excpected time of wait (7.5 sec)(250ms ticks)
WAITVARIANCE = 10   # +- wait time (2.5 sec)(250ms ticks)



class Hamburger:

    def __init__(self):
        self.name = "burger"
        self.time_remain = ORDERTIME

class Soup:

    def __init__(self):
        self.name = "soup"
        self.time_remain = ORDERTIME


class Order:

    def __init__(self):

        self.order = []         # the live order
        self.completed = []     # list of completed
        self.expired = 0         # number of failed orders
        self.refrence  = []     # the list where it reads orders and add to the order. 
        self.counter = 0        # where in the ref the order is cuurent at 
        self.wait = []          # waiting time between orders

    # Generates a list of all the orders during the game and all the wait between orders. 
    def generate_seed(self, seed):


        self.refrence = []      # throw away old orders
        self.wait = []          # throw away old waits
        self.counter = 0        # start from the first order again
        
        random.seed(seed)

        for i in range(ORDERCOUNT):
            self.refrence.append(random.choice([Hamburger,Soup])())
            self.wait.append(random.randint(WAITEXPECTED - WAITVARIANCE, WAITEXPECTED + WAITVARIANCE))
        
        self.wait[0] = 0    # so first wait is awasy zero 

    # waits and adds the necceary 
    def wait_and_add(self):

        if self.counter >= len(self.wait):   # all orders added
            return

        if self.wait[self.counter] == 0:
            self.add_to_order()
            return

        self.wait[self.counter] -=1
        

    # Takes a item from reffrence and add it to the atice order
    def add_to_order(self):

        self.order.append(self.refrence[self.counter])
        self.counter +=1

    # Call this every tick to to decreset the time_remaining of the items in order
    def decrease_time(self):
        orders_before = len(self.order)
        for item in self.order:
            item.time_remain -= 1
        self.order = [item for item in self.order if item.time_remain > 0]
        expired_orders = orders_before - len(self.order)
        self.expired += expired_orders
    
    # Helper funtion that removes a item from order
    def remove_from_order(self, index):
        del self.order[index]

    # Compares served items with the active orders. Returns how many matched.
    def check_served(self, served):
        matched = 0
        for name in served:
            for i in range(len(self.order)):
                if self.order[i].name == name:
                    self.completed.append(self.order.pop(i))
                    matched += 1
                    break   # stop after the first match
        return matched

    