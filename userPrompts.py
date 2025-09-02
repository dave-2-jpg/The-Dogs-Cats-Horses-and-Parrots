from animalManager import *
from animalSimulation import GameState
from main import type_write, print_animal_shop_list, print_animal_list, print_grocery_store


#adding pet logic
def buy_prompt(balance: int):
    type_write("Write the type of animal you would like to buy!")
    while True:
        animal_select = input("ENTER TYPE | (q)uit: ")

        if animal_select.lower() == 'q':
            return None, balance

        animal_key = animal_select.capitalize()

        if animal_key not in pets.keys():
            print(f"'{animal_select.upper()}' IS NOT IN THE LIST")
        elif balance < pets[animal_key].price:
            print(f"'{animal_key}' IS TOO EXPENSIVE")
        else:
            balance -= pets[animal_key].price
            print(f"YOU BOUGHT '{animal_key}' || YOUR BALANCE: ${balance}")
            return animal_key, balance

def name_pet(animal_key: str):
    type_write(f"Give a name for your '{animal_key}': ")
    while True:
        animal_name = input('ENTER NAME: ')
        if any(char.isdigit() for char in animal_name):
            print("INVALID NAME")
            continue
        else:
            add_animal(animal_name=animal_name, animal_type=animal_key)
            print("SUCCESS!")
            break

#pet interactions logic
def interact_pet():
    type_write(f"What animal do you want to interact with? ")
    while True:
        try:
            animal_index = int(input("ENTER ANIMAL NUMBER: "))
            if animal_index - 1 not in user_pets:
                print("NOT A VALID NUMBER")
            else:
                return user_pets[animal_index - 1]
        except ValueError:
            print("PLEASE ENTER A INDEX!")


def interact_choices(pet, treats, balance):
    type_write(f"What do you want to do with {pet.name}")
    while True:
        user_input = input("(f)eed | (p)lay | (c)lean | (s)ell | (v)iew needs | (q)uit: ").lower()
        match user_input:
            case 'f':
                if treats < pet.treatEaten:
                    print("YOU DON'T HAVE ENOUGH TREATS")
                    continue
                if pet.is_full:
                    print(f"{pet.name.capitalize()} IS FULL!")
                    continue
                treats -= pet.treatEaten
                type_write(f"You are feeding {pet.name.capitalize()}...")
                print(f"YOU HAVE FED {pet.name.capitalize()} <{pet.treatEaten}> TREATS!")
                # positive attributes
                pet.saturation += random.randint(1, 10)
                pet.happiness += random.randint(1, 5)
                # negative attributes
                pet.hygiene -= random.randint(1, 10)
                continue
            case 'p':
                if pet.is_tired:
                    print(f"{pet.name.capitalize()} IS TIRED!")
                    continue
                if pet.is_dirty:
                    print(f"{pet.name.capitalize()} IS TOO DIRTY")
                    continue
                type_write(f"You are playing with {pet.name.capitalize()}...")
                type_write(f"You guys played for {random.randint(10,61)} minutes")
                # positive attributes
                pet.happiness += random.randint(1, 10)
                pet.enjoyment += random.randint(5, 15)
                # negative attributes
                pet.hygiene -= random.randint(1, 10)
                pet.saturation -= random.randint(5, 15)
                continue
            case 'c':
                if not pet.is_dirty:
                    print(f"{pet.name.capitalize()} IS ALREADY CLEAN!")
                if not pet.is_happy:
                    print(f"{pet.name.capitalize()} IS TOO SAD TO BATHE")
                type_write(f"You are cleaning {pet.name.capitalize()}...")
                #positve attributes
                pet.happiness += random.randint(1, 5)
                pet.hygiene += random.randint(5, 10)
                #negative attributes
                pet.enjoyment += random.randint(-5, 5)
                continue
            case 's':
                type_write(f"YOU SOLD {pet.name.capitalize()} the {pet.__class__.__name__}")
                sell_animal(pet, balance)
                break
            case 'v':
                animal_info(pet)
                continue
            case 'q':
                break

#grocery store logic
def buy_snack(balance: int, treats: int,): #grocery is a 2D Data Struct
    type_write("What type of snack would you like to buy?")
    while True:
        pack_select = input("ENTER SNACK NAME | (q)uit: ").lower()

        if pack_select == 'q':
            return None, balance
        #check for item
        found_item = None
        for name, price, treatAmount in grocery_menu:
            if name == pack_select:
                found_item = (name, price, treatAmount)

        if found_item is None:
            print(f"'{pack_select}' IS NOT A VALID PACK")
        elif balance < found_item[1]:
            print(f"'{pack_select.capitalize()}' IS TOO EXPENSIVE")
        else:
            balance -= found_item[1]
            treats += found_item[2]
            print(f"YOU BOUGHT '{found_item[0]}' || YOUR BALANCE: ${balance} || YOU NOW HAVE <{treats}> TREATS")
            return treats, balance

def game_loop():
    game = GameState()
    type_write("What do you want to do?")
    while game.running:
        user_input = input("\n(g)o to shop | (p)rint your animals | (s)imulate day "
                           "| (i)nteract with animal | (b)uy food: | (e)nd game: ").lower()
        match user_input:
            case 'g':
                print_animal_shop_list(game.balance, game.treats)
                purchase_result = buy_prompt(game.balance)
                if purchase_result[0] is not None:
                    animal_key, game.balance = purchase_result
                    name_pet(animal_key)
            case 'p':
                print_animal_list(user_pets)
            case 's':
                if len(user_pets) > 0:
                    p = None
                    for pet in user_pets.values():
                        p = pet

                    if p:
                        game.advance_day(p)
                    type_write(game.return_stats(game.balance))
                else:
                    print("YOU MUST HAVE AN ANIMAL IN YOUR LIST TO SIMULATE")
            case 'i':
                print_animal_list(user_pets)
                if len(user_pets) > 0:
                    selected_pet = interact_pet()
                    interact_choices(selected_pet, game.treats, game.balance)
            case 'b':
                print_grocery_store(game.treats, game.balance)
                grocery_result = buy_snack(game.balance, game.treats)
                if grocery_result[0] is not None:
                    game.treats, game.balance = grocery_result

            case 'e':
                print("\n THANKS FOR PLAYING!")
                print_animal_list(user_pets)
                game.return_stats(game.balance)
                game.running = False
