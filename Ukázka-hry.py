import time

import random



stats = {
    "money": 0,
    "hp": 0,
    "max_hp": 0,
    "xp": 0,
    "armor_level": 0,
    "weapon_bonus":0.0,
    "weapon_level": 0,
}

weapon_list = {
    1: (25, 0.05, "Dagger"),
    2: (50, 0.12, "Sword" ),
    3: (100, 0.25, "Halberd"),
}

armor_list = {
    1: (50, 10),
    2: (75, 15),
    3: (150, 25),
}

BASE_MAX_HP = 100
price_multiplier = 1.0
normal_base_chance = 0.5
zombie_base_chance = 0.35
is_hard_mode = False

def set_difficulty(hard: bool):
    global price_multiplier, normal_base_chance, zombie_base_chance, is_hard_mode
    if hard:
        price_multiplier = 1.2
        normal_base_chance = 0.35
        zombie_base_chance = 0.25
        is_hard_mode = True
    else:
        price_multiplier = 1.0
        normal_base_chance = 0.5
        zombie_base_chance = 0.35
        is_hard_mode = False


def reset_stats():
    stats["money"] = 100
    stats["hp"] = BASE_MAX_HP
    stats["max_hp"] = BASE_MAX_HP
    stats["xp"] = 0
    stats["armor_level"] = 0
    stats["weapon_level"] = 0
    stats["weapon_bonus"] = 0.0


def init_stats():
    global stats
    stats["money"] = 100
    stats["hp"] = 100
    stats["max_hp"] = BASE_MAX_HP
    stats["xp"] = 250
    stats["weapon_bonus"] = 0.0
    stats["weapon_level"] = 0
    stats["armor_level"] = 0


def show_stats():
    print(
        "$: "
        + str(stats["money"])
        + "...HP: "
        + str(stats["hp"])
        + "/"
        + str(stats["max_hp"])
        + "...XP: "
        + str(stats["xp"])
        + "...Win bonus: "
        + str(stats["weapon_bonus"])
        + "%"
    )


def buy_armor(level):
    if level <= stats["armor_level"]:
        print("You already have this armor or better.")
        return

    cost, bonus = armor_list[level]
    if stats["money"] < cost:
        print("You don't have enough money!")
        return

    stats["money"] -= cost
    stats["armor_level"] = level
    stats["max_hp"] = BASE_MAX_HP + bonus
    stats["hp"] = stats["max_hp"]
    print(f"Armor lvl.{level} bought! Max HP is now {stats['max_hp']}.")


def game_menu():
    print("Welcome to RPG Game!")
    print("====================")
    print("1. Go to Training Arena")
    print("2. Go to Fight Arena")
    print("3. Go to Pub")
    print("4. Go to Tavern")
    print("5. Show stats")
    print("--------------------")
    print("Type 'q' to quit")

    menu_choice()

    game()


def show_pub():
    print("Welcome to the PUB")
    print("====================")
    show_stats()
    print("")
    beer_cost = round(3 * price_multiplier)
    soup_cost = round(5 * price_multiplier)
    bread_cost = round(1 * price_multiplier)
    potion_cost = round(15 * price_multiplier)
    print(f"1. Buy beer ..... {beer_cost}$ (+ 2HP)")
    print(f"2. Buy soup ..... {soup_cost}$ (+ 5HP)")
    print(f"3. Buy bread .... {bread_cost}$ (+ 1HP)")
    print(f"4. Buy potion ... {potion_cost}$ (+ 10HP)")
    print("")
    print("------Quit to main menu------")
    print("")

    choice = input("Menu choice:")
    if choice == "1":
        if stats["money"] >= beer_cost:
            stats["money"] -= beer_cost
            stats["hp"] += 2
            print("You bought a beer! Adding 2HP.")
        else:
            print("You don't have enough money!")

    if choice == "2":
        if stats["money"] >= soup_cost:
            stats["money"] -= soup_cost
            stats["hp"] += 5
            print("You bought a soup! Adding 5HP.")
        else:
            print("You don't have enough money!")

    if choice == "3":
        if stats["money"] >= bread_cost:
            stats["money"] -= bread_cost
            stats["hp"] += 2
            print("You bought a beer! Adding 1HP.")
        else:
            print("You don't have enough money!")

    if choice == "4":
        if stats["money"] >= potion_cost:
            stats["money"] -= potion_cost
            stats["hp"] += 10
            print("You bought a potion! Adding 10HP.")
        else:
            print("You don't have enough money!")

    if choice == "q":
        print("Thank you for shopping!")
        game_menu()

    if choice not in ["1", "2", "3", "4", "q"]:
        print("Invalid choice")
        show_pub()


def show_training():
    print("Welcome to the training Arena!")
    print("====================")


def show_fighting():
    print("Welcome to the Fighting Arena!")
    print("====================")
    show_stats()
    print("")
    print("1. Normal mode")
    print("2. Zombie mode")
    print("3. Boss fight")
    print("")
    print("------Quit to main menu------")

    choice = input("Menu choice:")
    if choice == "q":
        print("Thank you for fighting!")
        game_menu()
        return

    if choice not in ["1", "2", "3", "q"]:
        print("Invalid choice")
        show_fighting()
        return

    if stats["hp"] == 0:
        print("You cant play (no HP)")
        show_fighting()
        return

    if choice == "1":
        print("Get ready!")
        time.sleep(1)
        print("3")
        time.sleep(1)
        print("2")
        time.sleep(1)
        print("1")
        time.sleep(1)
        print("Fight!")

        win_chance = min(0.90, 0.5 + stats["weapon_bonus"])
        if random.random() < win_chance:
            stats["xp"] += random.randint(10, 15)
            stats["money"] += random.randint(1, 5)
            print("You have won!")

            show_fighting()
        else:
            stats["hp"] -= 5
            print("You have lost!")

            show_fighting()


    if choice == "2":
        if stats["xp"] < 150:
            print("You cant play (Not enough XP)")
            show_fighting()
            return

        print("Zombies are coming!")
        time.sleep(1)
        print("3")
        time.sleep(1)
        print("2")
        time.sleep(1)
        print("1")
        time.sleep(1)
        print("Fight!")

        win_chance = min(0.90, 0.35 + stats["weapon_bonus"])
        if random.random() < win_chance:
            stats["xp"] += random.randint(20, 30)
            stats["money"] += random.randint(10, 15)
            print("You have won!")

            show_fighting()
        else:
            stats["hp"] -= random.randint(10, 20)
            print("You have lost!")

            show_fighting()

    if choice == "3":
        if stats["xp"] < 250:
            print("You cant play (Not enough XP)")
            show_fighting()
            return

        print("Boss is spawning!")
        print("3")
        time.sleep(1)
        print("2")
        time.sleep(1)
        print("1")
        time.sleep(1)
        print("Fight!")

        def run_phase(length):
            keys = ['w', 'a', 's', 'd']
            sequence = random.choices(keys, k=length)

            print("Press this sequence:", ' '.join(sequence))

            for expected in sequence:
                key = input("Your key: ").strip().lower()
                if key != expected:
                    print("Failed this phase!")
                    return False
            print("Phase succeeded!")
            return True

        if run_phase(3) and run_phase(4) and run_phase(5):
            print("You defeated the boss!")
            show_endscreen()
        else:
            print("You lost!")
            show_fighting()


def show_tavern():
    print("Welcome to the Tavern!")
    print("====================")
    show_stats()
    print("")
    print("1. Armor")
    print("2. Weapons")
    print("")
    print("------Quit to main menu------")
    print("")

    choice = input("Menu choice:")
    if choice == "1":
        print("-----Armors-----")
        for lvl in sorted(armor_list):
            cost, bonus = armor_list[lvl]
            mult_cost = round(cost * price_multiplier)
            print(f"{lvl}. Armor lvl.{lvl} : {mult_cost}$ (+ {bonus} HP)")

        armor_choice = input("Menu choice:")

        if armor_choice == "q":
            print("Thank you for shopping!")
            game_menu()
            return

        if armor_choice not in ["1", "2", "3"]:
            print("Invalid armor.")
            show_tavern()
            return

        level = int(armor_choice)
        if level <= stats["armor_level"]:
            print("You already have this armor or better.")
            show_tavern()
            return

        cost, bonus = armor_list[level]
        mult_cost = round(cost * price_multiplier)
        if stats["money"] < mult_cost:
            print("You don't have enough money!")
            show_tavern()
            return

        stats["money"] -= mult_cost
        stats["armor_level"] = level
        stats["max_hp"] = BASE_MAX_HP + bonus
        stats["hp"] = stats["max_hp"]
        print(f"You have bought Armor lvl.{level}! Max HP now {stats['max_hp']}")

    elif choice == "2":
        print("-----Weapons-----")
        for lvl in sorted(weapon_list):
            cost, bonus, name = weapon_list[lvl]
            mult_cost = round(cost * price_multiplier)
            print(f"{lvl}. {name} : {mult_cost}$ (+{int(bonus * 100)}% win chance)")

        weapon_choice = input("Menu choice:")
        if weapon_choice == "q":
            print("Thank you for shopping!")
            game_menu()
            return

        if weapon_choice not in ["1", "2", "3"]:
            print("Invalid weapon.")
            show_tavern()
            return

        level = int(weapon_choice)
        if level <= stats["weapon_level"]:
            print("You already have this weapon tier or better.")
            show_tavern()
            return

        cost, bonus, name = weapon_list[level]
        mult_cost = round(cost * price_multiplier)
        if stats["money"] < mult_cost:
            print("You don't have enough money!")
            show_tavern()
            return

        stats["money"] -= mult_cost
        stats["weapon_level"] = level
        stats["weapon_bonus"] = bonus
        print(f"You bought {name}! Win chance +{int(bonus * 100)}%.")
    elif choice == "q":
        print("Thank you for visiting the Tavern!")
        game_menu()
    else:
        print("Invalid choice")
        show_tavern()


def show_endscreen():
    print("Thank you for playing!")
    print("======================")
    print("-----Your stats-----")
    show_stats()
    print("")
    print("1. HARD MODE")
    print("2. Keep playing")
    print("")
    print("Hard mode will restart your progres!")
    print("")
    print("-------Exit-------")

    choice = input("Menu choice:")
    if choice == "1":
        reset_stats()
        set_difficulty(True)
        print("Hard mode activated: shops are 20% pricier and fights are harder.")
        return

    if choice == "2":
        game_menu()

    if choice == "q":
        exit()

    if choice not in ["1", "2", "q"]:
        print("Invalid choice.")
        show_endscreen()
        return

def menu_choice():
    choice = input("Menu choice:")

    if choice == "1":
        show_training()
    elif choice == "2":
        show_fighting()
    elif choice == "3":
        show_pub()
    elif choice == "4":
        show_tavern()
    elif choice == "5":
        show_stats()
    elif choice == "q":
        print("Thank you for playing!")
        exit()
    else:
        print("Invalid choice")


def game():
    game_menu()


def init():
    init_stats()

    game()


init()
