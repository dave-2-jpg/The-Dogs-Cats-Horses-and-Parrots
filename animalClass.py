import random
class Animal:

    def __init__(self, name, age):
        self.name = name
        self.age = age

        # base stats
        self.saturation = 80
        self.enjoyment = 50
        self.hygiene = 70
        self.happiness = 80

        # status
        self.is_dirty = False
        self.is_tired = False
        self.is_full = False
        self.is_content = True

        self.gender = "Male" if random.randint(0, 2) == 1 else "Female"


    #APPETITE
    def is_hungry(self):
        print(f"{self.name} is hungry!")
        self.is_full = False
    def has_eaten(self):
        print(f"{self.name} is full!")
        self.is_full = True

    #ENJOYMENT - depends on animal
    def wants_play(self):
        print(f"{self.name} wants to play!")
        self.is_tired = False
        pass
    def has_played(self):
        print(f"{self.name} is tired")
        self.is_tired = True

    #HYGIENE
    def is_unclean(self):
        print(f"{self.name} is dirty!")
        self.is_dirty = True
    def is_clean(self):
        print(f"{self.name} is clean!")
        self.is_dirty = False

    #HAPPINESS
    def is_sad(self):
        print(f"{self.name} is sad!")
        self.is_content = False

    def is_happy(self):
        print(f"{self.name} is happy!")
        self.is_content = True