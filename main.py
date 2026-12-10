import time
from userPrompts import *
import os

def clear_screen():
    if os.name == 'nt':
        _ = os.system('cls')
    else:
        _ = os.system('clear')

#functions
def type_write(text: str, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def print_animal_shop_list(balance, treats):
    print("----------------------------")
    type_write("Animal Shop")
    for pet in pets:
        print(f"|{pet}: ${pets[pet].price}|")
       # time.sleep(0.1)
    print("---------------------------------")
    print(f"YOUR BALANCE: ${balance} | YOUR TREATS: <{treats}>")

def print_grocery_store(treats, balance):
    print("----------------------------")
    type_write("Grocery Store")
    for package in grocery_menu:
        print(f"{package[0].capitalize()}: <{package[2]}> TREATS | ${package[1]}")
    print("---------------------------------")
    print(f"YOUR TREATS: <{treats}> | YOUR BALANCE: ${balance}")

def print_animal_list(pet_dict: dict):
    print("{-------------------------------------------}")
    if not pet_dict:
        print(f"YOU HAVE {pet_count} PETS!")
    else:
        for index, pet in pet_dict.items():
            print(f"{index + 1}. {pet.name.capitalize()} the {pet.__class__.__name__} | "
                f" AGE: {pet.age} months | WEIGHT: {pet.weight}kg | HYGIENE {pet.hygiene}/100 "
                  f"| ENJOYMENT {pet.enjoyment}/100 | HAPPINESS {pet.happiness}/100 | SATURATION {pet.saturation}/100")
            #time.sleep(200)
    print("{-------------------------------------------}")

def main():
    type_write("Welcome to DOGS, CARS, HORSES and the PARROTS!")
    type_write("-----------------------------------------------")
    game_loop()

if __name__ == '__main__':
    main()


