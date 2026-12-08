from dataclasses import dataclass


@dataclass
class Creature:
    name: str
    species: str
    level: int
    health: float


def show_creature(c):
    print(f"Name: {c.name} | Species: {c.species} | Level: {c.level} | Health: {c.health}")


creature1 = Creature("Dragon", "Friar Fliers", 20, 180.0)
creature2 = Creature("Golem", "Stone Smashers", 5, 70.0)
creature3 = Creature("Goblin", "Green Sprites", 12, 85.0)

show_creature(creature1)
show_creature(creature2)
show_creature(creature3)

creature2.level = 10
creature2.health = 75.5

print("\nAfter updating creature2:")
show_creature(creature1)
show_creature(creature2)
show_creature(creature3)

while True:
    name = input("\nEnter creature name: ")
    species = input("Enter creature species: ")

    try:
        level = int(input("Enter level (whole number): "))
    except ValueError:
        print("Invalid level: please enter a whole number")
        continue

    try:
        health = float(input("Enter health (number): "))
    except ValueError:
        print("Invalid health: please enter a valid number like 50 or 75.5")
        continue

    user_creature = Creature(name, species, level, health)
    print("\nNew Creature Created:")
    show_creature(user_creature)
    break
