class Bag:
    def __init__(self, color, capacity):
        self.color = color
        self.capacity = capacity
        self.waterproofed = False
        self.contents = [] 
        self.carrying = False
        
    def waterproof(self):
        self.waterproofed = True
        print(f"The {self.color} bag of capacity {self.capacity} is now waterproofed.")

    def fill(self):
        if not self.full:
            self.full = True
            print(f"The {self.color} bag of capacity {self.capacity} is now full.")
        else:
            print(f"The {self.color} bag of capacity {self.capacity} is already full.")

    def is_full(self):
        return len(self.contents) >= self.capacity
    
    def store(self, item):
        if not self.is_full():
            self.contents.append(item)
            print(f"Stored {item} in the {self.color} bag.")
            if self.is_full():
                print(f"The {self.color} bag is now full (capacity {self.capacity}).")
        else:
            print(f"Cannot store {item}, the bag is full erkanave.")
    
    def take_out(self, item):
        if item in self.contents:
            self.contents.remove(item)
            print(f"Removed {item} from the {self.color} bag.")
            print(f"Current contents: {self.contents}")
        else:
            print(f"{item} is not in the {self.color} bag.")
            print(f"Current contents: {self.contents}")

    def carry(self):
        self.carrying = True
        print(f"Carrying the {self.color} bag with {len(self.contents)} items.")
    
    def keep_down(self, item):
        if item in self.contents:
            print(f"Kept down {item} in the {self.color} bag, so it will no shift.")
        else:
            print(f"{item} is not in the {self.color} bag.")
    

mybag = Bag("green", 3)
mybag.store("notebook")
mybag.store("pencil")
mybag.store("water bottle")
mybag.store("snacks")
mybag.take_out("pencil")
mybag.store("snacks")
mybag.carry()
mybag.keep_down("notebook")
mybag.keep_down("pen")


"""  
scl_bag = Bag("red", 20)
print(scl_bag.color)
print(scl_bag.capacity)
print(scl_bag.waterproofed)
print(scl_bag.full)
scl_bag.waterproof()
scl_bag.fill()
print(scl_bag.is_full())
"""