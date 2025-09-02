import random
from main import type_write
from animalManager import pet_count, user_pets

class GameState:
    def __init__(self):
        self.balance = 150
        self.treats = 30
        self.day = 0
        self.running = True

        self.overall_events = []

    def advance_day(self, pet):
        self.day += 1
        self.decay_pet_attributes(pet)
        if random.random() < 0.6:
            self.balance += pet.price * 0.25
        if random.random() < 0.1:
            self.random_event(pet)

    def decay_pet_attributes(self, pet):
        i = random.randint(1, 5) #attributes
        match i:
            case 1:
                pet.saturation -= random.randint(1, 10)
                return f"'{pet.name}' is feeling hungry..."
            case 2:
                pet.enjoyment -= random.randint(1, 10)
                return f"'{pet.name}' is getting bored..."
            case 3:
                pet.hygiene -= random.randint(1, 10)
                return f"'{pet.name}' is getting dirty..."
            case 4:
                pet.happiness -= random.randint(1, 10)
                return f"'{pet.name}' is feeling sad..."


    def random_event(self, pet):
        if random.random() < 0.3: #30% chance
            event = random.choice(['vet_bill', 'naughty_animal', 'animal_death',
                                   'generous_customer', 'doctor', 'pet_value'])
            self.handle_event(event, pet)

    def handle_event(self, event_type, pet):
        events = {'vet_bill': lambda: self.remove_money(round(self.balance * 0.25, 0) , f"The vet charges you 25% for their services"),
                  'naughty_animal': lambda: self.remove_treats(round(self.treats * 0.15, 0), f"'{pet.name}' ate 15% of your snacks!"),
                  'animal_death': lambda: self.death(pet, f"'{pet.name}' has died!", pet_count),
                  'generous_customer': lambda: self.give_treats(round(self.treats * 0.2, 0), f"A random customer gave you some treats!"),
                  'doctor': lambda: self.boost_stats(pet, f"The doctor visited '{pet.name}' and boosted its stats!"),
                  'pet_value': lambda: self.increase_pet_value(round(pet.price * (1 + random.random()), 0), pet, f"'{pet.name}' got a boost!")}
        events[event_type]()


    #modifiers
    def remove_money(self, amount, message):
        self.balance -= amount
        type_write(f"\n {message} Balance: ${self.balance}")
        self.overall_events.append(f"Day {self.day}: {message}")

    def add_money(self, amount, message):
        self.balance -= amount

        type_write(f"\n {message} Balance: ${self.balance}")
        self.overall_events.append(f"Day {self.day}: {message}")

    def death(self, pet, message, pet_count):
        key_to_delete = None
        for key, value in user_pets.items():
            if value == pet:
                key_to_delete = key
                break

        if key_to_delete:
            del user_pets[key_to_delete]

        pet_count -= 1
        type_write(f"\n {message} | Animals Remaining: {pet_count}")
        self.overall_events.append(f"Day {self.day}: {message}")


    def remove_treats(self, amount, message):
        self.treats -= amount
        type_write(f"\n {message} | Treats: <{self.treats}>")
        self.overall_events.append(f"Day {self.day}: {message}")


    def give_treats(self, amount, message):
        self.treats += amount
        type_write(f"\n {message} | Treats: <{self.treats}>")
        self.overall_events.append(f"Day {self.day}: {message}")

    def boost_stats(self, pet, message):
        pet.hygiene += random.randint(15, 30)
        pet.hygiene += random.randint(15, 30)
        type_write(f"\n {message}")
        self.overall_events.append(f"Day {self.day}: {message}")

    def increase_pet_value(self, amount, pet, message):
        pet.price += amount
        type_write(f"\n {message}")
        self.overall_events.append(f"Day {self.day}: {message}")

    def return_stats(self, balance):
        return f"Day: {self.day} \n| Balance: ${balance} | Treats: <{self.treats}>"


