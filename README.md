# 🐾 Animal Manager

A text-based pet shop game for the terminal, written in Python. Buy dogs, cats, horses and parrots, give each one a name, and keep them fed, clean and happy. Each day you simulate earns money and can trigger random events.

## Features

- **Animal shop:** buy four kinds of animals, each with its own price, weight range and appetite
- **Pet care:** feed, play with, clean, inspect or sell each animal
- **Pet stats:** each animal tracks hygiene, enjoyment, happiness and saturation (fullness) on a 0–100 scale
- **Grocery store:** buy packs of treats to feed your animals
- **Day simulation:** each day your stats drop a little, you may earn money, and a random event may happen
- **Random events:** vet bills, naughty pets eating your treats, generous customers, doctor visits, value boosts and even pet deaths
- **Typewriter text:** messages print one character at a time, like a retro game

## Requirements

- Python **3.10 or newer** (the game uses `match` statements)
- No outside packages, only the standard library

## Getting Started

```bash
git clone https://github.com/<your-username>/animal-manager.git
cd animal-manager
python main.py
```

## How to Play

You start with **$150** and **30 treats**. From the main menu, choose:

| Key | Action |
|---|---|
| `g` | Go to the animal shop and buy a pet |
| `p` | Print a list of your animals and their stats |
| `s` | Simulate a day |
| `i` | Interact with one of your animals |
| `b` | Buy treats at the grocery store |
| `e` | End the game |

### Animals

| Animal | Price | Weight | Treats per meal | Favourite activity |
|---|---|---|---|---|
| Dog | $100 | 2–90 kg | 15 | Going for a walk |
| Cat | $500 | 2–6 kg | 5 | Playing with a ball of yarn |
| Horse | $1,000 | 300–1,000 kg | 50 | Going for a ride |
| Parrot | $5,000 | 1–4 kg | 2 | Talking with you |

Every animal gets a random age (0–36 months) and a random sex.

### Interacting with an animal

| Key | Action | Effect |
|---|---|---|
| `f` | Feed | + saturation, + happiness, − hygiene |
| `p` | Play | + happiness, + enjoyment, − hygiene, − saturation |
| `c` | Clean | + hygiene, + happiness, ± enjoyment |
| `s` | Sell | Sells the animal for 20% of its price |
| `v` | View needs | Shows the animal's full stats and status |
| `q` | Quit | Goes back to the main menu |

### Grocery store

| Pack | Price | Treats |
|---|---|---|
| Bite pack | $10 | 5 |
| Small pack | $100 | 50 |
| Medium pack | $500 | 250 |
| Large pack | $1,000 | 500 |
| Monarch pack | $2,000 | 1,000 |

Type the pack's full name (for example `small pack`) to buy it.

### Simulating a day

Each simulated day:

- One of your animal's stats drops by 1–10 points
- There's a 60% chance you earn 25% of the animal's price
- There's a small chance of a random event:

| Event | What happens |
|---|---|
| Vet bill | You lose 25% of your balance |
| Naughty animal | Your pet eats 15% of your treats |
| Generous customer | You get 20% more treats |
| Doctor visit | Your pet's stats get a boost |
| Value boost | Your pet becomes worth more |
| Animal death | Your pet dies and is removed |

## Project Structure

```
Animal Manager/
├── main.py              # Entry point, screen printing and typewriter text
├── userPrompts.py       # Menus, user input and the main game loop
├── animalManager.py     # Pet storage, buying, selling, pet info and the grocery menu
├── animalSimulation.py  # GameState: days, stat decay and random events
├── animalClass.py       # Base Animal class with stats and status flags
└── animalTypes.py       # Dog, Cat, Horse and Parrot subclasses
```

## Known Issues

- Treats spent and money earned while interacting with an animal (feeding, selling) aren't saved back to the game state.
- Simulating a day only affects the last animal in your list.
- `add_money()` subtracts money instead of adding it.
- The doctor visit boosts hygiene twice instead of boosting two different stats.
- Weight is chosen once per animal type, so all animals of the same type weigh the same.
- Stats aren't capped, so they can go above 100 or below 0.
- The welcome message says "CARS" instead of "CATS".

## Future Ideas

- Save and load your game
- Fix the issues above and cap stats between 0 and 100
- Let animals age over time
- Add more animal types and events

## License

Free to use and modify for personal and educational projects.
