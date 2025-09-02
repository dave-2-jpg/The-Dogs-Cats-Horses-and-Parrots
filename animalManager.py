
from animalTypes import *

#pet list
pets = {'Dog': Dog,
        'Cat': Cat,
        'Horse': Horse,
        'Parrot': Parrot}

user_pets = {}
pet_count = 0

#grocery store

#BITE PACK - $10 - 5 TREATS
#SMALL PACK - $100 - 50 TREATS
#MEDIUM PACK - $500    - 250 TREATS
#MEDIUM PACK - $1,000   - 500 TREATS
#KING PACK - $2,000  - 1,000 TREATS

grocery_menu = [("bite pack", 10, 5), ("small pack", 100, 50),
           ("medium pack", 500, 250), ("large pack", 1000, 500), ("monarch pack", 2000, 1000)]

def add_animal(animal_name: str, animal_type: str):
    global pet_count
    rand_age = random.randint(0, 36) #months
    if animal_type in pets: #checks if animal type is in immutable pet dict
        cls = pets[animal_type] #stores the class of animal as string
        user_pets[pet_count] = (cls(name=animal_name, age=rand_age)) #stores the animal object in user dict
        pet_count += 1
        print(f"Added {animal_name} the {animal_type}. Total pets: {len(user_pets)}")
        return
    else:
        print(f"Unknown animal type: {animal_type}")
    pet_count += 1

def sell_animal(pet, balance):
    global pet_count
    for key, value in user_pets.items():
        if value == pet:
            balance += pet.price * 0.2
            user_pets.pop(key)
            pet_count -= 1
            return balance
    print("Pet not found!")

def animal_info(pet):
    print("*************************************************")
    print(f"NAME: {pet.name}")
    print(f"WEIGHT: {pet.weight}| SEX: {pet.gender} | {pet.age // 12} YEARS OLD")
    print(f"STATS")
    print(f"------")
    print(f" AGE: {pet.age} months | WEIGHT: {pet.weight}kg | HYGIENE {pet.hygiene}/100 "
                  f"| ENJOYMENT {pet.enjoyment}/100 | HAPPINESS {pet.happiness}/100 | SATURATION {pet.saturation}/100")
    print(f"STATUS")
    print(f"Hungry? {'No' if pet.is_full else 'Yes'}")
    print(f"Dirty? {'Yes' if pet.is_dirty else 'No'}")
    print(f"Tired? {'Yes' if pet.is_tired else 'No'}")
    print(f"Happy? {'Yes' if pet.is_content else 'No'}")
    print("****************************************************")



if __name__ == '__main__':
    current_module = sys.modules[__name__]
    print(f"ANIMAL MANAGER FUNCTIONS")
    for name, obj in inspect.getmembers(current_module):
        if inspect.isfunction(obj):
            print(f"- {name}()")

