class Tomato:

    STATES = ["raw", "blended", "cooked"]

    def __init__(self):
        self.state = "raw"

    def change_state(self, new_state):
        if new_state in self.STATES:
            self.state = new_state
        else:
            print("tomate invalid state")


class Meat:

    STATES = ["raw", "cooked"]

    def __init__(self):
        self.state = "raw"

    def change_state(self, new_state):
            if new_state in self.STATES:
                self.state = new_state
            else:
                print("meat invalid state")

class Bread:
        pass

class Plate:

    VALID_INGREDIENT = [Tomato, Meat, Bread]

    def __init__(self):
          self.holding = []
          self.empty = True

    def plate_ingredient(self, ingredient):

        if not isinstance(ingredient, tuple(self.VALID_INGREDIENT)):
            print("Invalid ingredient")
            return False

        if self.empty == True:

            if isinstance(ingredient, Tomato):
                if ingredient.state != "cooked":
                    print("tomato must be cooked")
                    return False
                
            elif isinstance(ingredient, Meat):
                print("bread has to be on plate")
                return False
                
            self.holding.append(ingredient)
            self.empty = False
            return True
        
        if self.empty == False:

            if any(isinstance(item, Bread) for item in self.holding):   # kollar om det är bnöd som finns

                if isinstance(ingredient, Tomato):
                    print("plate needs to be empty")
                    return False

                elif isinstance(ingredient, Bread):
                    print("bread already on plate")
                    return False
                
                elif isinstance(ingredient,Meat):

                    if any(isinstance(item, Meat) for item in self.holding):    #kollar om det redan finns kött 
                        print("meat already on plate")
                        return False

                    if ingredient.state != "cooked":
                        print("Meat must be cooked")
                        return False

                self.holding.append(ingredient)
                return True
            
            else:
                print("plate occupied")
                return False
            