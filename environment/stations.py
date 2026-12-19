
from . import items


class Stove:

    VALID_INGREDIENT = [items.Tomato, items.Meat]

    def __init__(self):
        self.in_use = False  
        self.holding = []
        self.finished = False  # finhsed cooking ?
        self.timer = 0

    def place(self, ingredient):

        if self.in_use == True:
            print("stove in use")
            return False

        if not isinstance(ingredient, tuple(self.VALID_INGREDIENT)):
            print("invalid ingredient")
            return False

        if isinstance(ingredient, items.Tomato):

            if ingredient.state != "blended":
                print("tomato must be blended or is already cooked")
                return False
            
        if isinstance(ingredient, items.Meat):
            if ingredient.state != "raw":
                print("meat already cooked")
                return False

        self.holding.append(ingredient)
        self.in_use = True
        self.timer = 5      # timer på 5 tick kan bestama tick rate sedan och mactcha antal ticks som behövs
        return True                      

    def update(self):       # kallas varje tick 

        if self.in_use and not self.finished:
            self.timer -= 1

            if self.timer == 0:
                self.finished = True
                self.holding[0].change_state("cooked")

    def take(self):

        if self.finished != True:
            print("still cooking")
            return None
        
        item = self.holding.pop()
        self.in_use = False
        self.finished = False
        self.timer = 0
        return item
        
        

class Blender:

    VALID_INGREDIENT = items.Tomato

    def __init__(self):
        self.in_use = False  
        self.holding = []
        self.finished = False  # finhsed blending?
        self.timer = 0

    def place(self, ingredient):

        if self.in_use == True:
            print("blender in use")
            return False

        if not isinstance(ingredient, items.Tomato):
            print("invalid ingredient: only accept tomato")
            return False

        #borde nog behöva en is tomat check if fall nått broke checka här 

        if ingredient.state != "raw":
            print("only accpets raw tomatos")
            return False

        self.holding.append(ingredient)
        self.in_use = True
        self.timer = 3      # timer på 5 tick kan bestama tick rate sedan och mactcha antal ticks som behövs
        return True   

    def update(self):       # kallas varje tick 

        if self.in_use and not self.finished:
            self.timer -= 1

            if self.timer == 0:
                self.finished = True
                self.holding[0].change_state("blended")


    def take(self):

        if self.finished != True:
            print("still blending")
            return None
        
        item = self.holding.pop()
        self.in_use = False
        self.finished = False
        self.timer = 0
        return item
    
class WorkCounter:

    VALID_ITEMS = [items.Tomato, items.Meat, items.Bread, items.Plate]

    def __init__(self):

        self.occupied = False
        self.holding = []        # vad som finns på bordet

    def place(self, item):

        if not isinstance(item, tuple(self.VALID_ITEMS)):
            print("invalid item")
            return False

        if self.occupied == False:
            self.holding.append(item)
            self.occupied = True
            return True
            
        if self.occupied == True:

            if isinstance(self.holding[0],items.Plate):
                
                return self.holding[0].plate_ingredient(item)

        print ("counter occupied")
        return False

    def take(self):
        if self.occupied == False:
            return None
        self.occupied = False
        return self.holding.pop()
    

class ServingWindow:

    VALID_ITEM = items.Plate

    def __init__(self):
        self.holding = []

    def place(self,item):

        if not isinstance(item,items.Plate):
            print ("needs to be on a plate")
            return False

        if item.empty:
            print ("plate is empty")
            return False
        
        if not isinstance(item.holding[0], items.Tomato) and len(item.holding) < 2: # ifall bara bröd
            print("order not finished: it just bread :( )")
            return False

        self.holding.append(item)
        return True
    
    # gets called every tick clearar det den håller 
    def serv(self):

        served = []

        for plate in self.holding:
            if isinstance(plate.holding[0], items.Tomato):
                served.append("soup")
            else:
                served.append("hamburger")
        self.holding = []
        return served    

class Trashcan:

    def place(self, item):
        return True



                
class TomatoDeposts:

    def __init__(self):
        pass

    def take(self):
        tomato = items.Tomato()
        return tomato

class MeatDeposts:

    def __init__(self):
        pass

    def take(self):
        tomato = items.Meat()
        return tomato


class BreadDeposts:

    def __init__(self):
        pass

    def take(self):
        tomato = items.Bread()
        return tomato

class PlateDeposts:

    def __init__(self):
        pass

    def take(self):
        tomato = items.Plate()
        return tomato

