import random
import time
import os

RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
BLUE   = "\033[94m"
PURPLE = "\033[95m"
CYAN   = "\033[96m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

stats = {
    "money": 0,
    "hp": 0,
    "max_hp":100,
    "xp": 0,
    "armor": None,
    "weapon":None,
    "damage_bonus": 0,
    "name": "",
    "potions": {
        "Small Potion": 0,
        "Medium Potion": 0,
        "Large Potion": 0,
        "Strength Potion": 0,
    },
    "skill_points": 0,
    "special_bonus": 0,
    "unlocked_skills": [],

    "kill_counter": {
    # World 1
        "Goblin": 0,
        "Orc": 0,
        "Dark Knight": 0,
        "Witch": 0,
    # World 2
        "Troll": 0,
        "Swamp Witch": 0,
        "Undead Knight": 0,
        "Banshee": 0,
    # World 3
        "Fire Demon": 0,
        "Lava Golem": 0,
        "Shadow Assassin": 0,
        "Phoenix": 0,
    # Bosses
        "Dragon": 0,
        "Hydra": 0,
        "Titan": 0,
},
    "world": 1,
    "worlds_unlocked": 1,
    "world_kills": 0,
}

witch_hp = random.randint(110, 125)

WORLDS = [
    {
        "name": "Darkwood Forest",
        "emoji": "🌲",
        "enemies": [
            {"name": "Goblin", "hp": 30, "max_hp": 30, "attack": (4, 10), "drop_chance": 0.20, "reward_money": (10, 20), "reward_xp": (5, 10)},
            {"name": "Orc", "hp": 60, "max_hp": 60, "attack": (15, 20), "drop_chance": 0.35, "reward_money": (20, 35), "reward_xp": (10, 20)},
            {"name": "Dark Knight", "hp": 85, "max_hp": 85, "attack": (25, 27), "drop_chance": 0.50, "reward_money": (35, 55), "reward_xp": (20, 35)},
            {"name": "Witch", "hp": witch_hp, "max_hp": witch_hp, "attack": (26, 28), "drop_chance": 0.65, "reward_money": (50, 75), "reward_xp": (30, 50)},
        ],
        "boss": {"name": "Dragon", "hp": 350, "max_hp": 350, "attack": (30, 50), "reward_money": (100, 200), "reward_xp": (50, 80), "special": {"name": "Fireball", "damage": (60, 90), "message": "🔥 The Dragon unleashes a Fireball for {dmg} damage!"}}
    },
    {
        "name": "Cursed Swamp",
        "emoji": "🌿",
        "enemies": [
            {"name": "Troll", "hp": 90, "max_hp": 90, "attack": (18, 25), "drop_chance": 0.25, "reward_money": (30, 45),"reward_xp": (15, 25)},
            {"name": "Swamp Witch", "hp": 110, "max_hp": 110, "attack": (25, 33), "drop_chance": 0.35,"reward_money": (45, 65), "reward_xp": (25, 40)},
            {"name": "Undead Knight", "hp": 130, "max_hp": 130, "attack": (30, 40), "drop_chance": 0.45,"reward_money": (60, 85), "reward_xp": (35, 55)},
            {"name": "Banshee", "hp": 150, "max_hp": 150, "attack": (35, 45), "drop_chance": 0.55,"reward_money": (80, 110), "reward_xp": (45, 65)},
        ],
        "boss": {"name": "Hydra", "hp": 500, "max_hp": 500, "attack": (40, 65), "reward_money": (200, 350), "reward_xp": (80, 130), "special": {"name": "Acid Spit", "damage": (70, 100), "message": "☠️ The Hydra spits acid for {dmg} damage!"} }
    },
    {
        "name": "Volcanic Realm",
        "emoji": "🌋",
        "enemies": [
            {"name": "Fire Demon", "hp": 120, "max_hp": 120, "attack": (35, 45), "drop_chance": 0.30, "reward_money": (40, 60), "reward_xp": (25, 40)},
            {"name": "Lava Golem", "hp": 150, "max_hp": 150, "attack": (40, 52), "drop_chance": 0.40, "reward_money": (55, 75), "reward_xp": (35, 50)},
            {"name": "Shadow Assassin", "hp": 130, "max_hp": 130, "attack": (45, 58), "drop_chance": 0.50, "reward_money": (60, 85), "reward_xp": (40, 60)},
            {"name": "Phoenix", "hp": 170, "max_hp": 170, "attack": (50, 65), "drop_chance": 0.65, "reward_money": (75, 100), "reward_xp": (50, 70)},
        ],
        "boss": {"name": "Titan",  "hp": 700, "max_hp": 700, "attack": (55, 80), "reward_money": (350, 500), "reward_xp": (130, 200), "special": {"name": "Earthquake", "damage": (80, 120), "message": "🌋 The Titan slams the ground for {dmg} damage!"}}
    },
]

TRAINING_DUMMIES = [
    {"name": "Dummy 1", "hp": 15, "max_hp": 15, "attack": (2, 7)},
    {"name": "Dummy 2", "hp": 45, "max_hp": 45, "attack": (10, 18)},
    {"name": "Dummy 3", "hp": 65, "max_hp": 65, "attack": (20, 25)},
]

ARMORS = [
    {"name": "Leather Armor", "max_hp_bonus": 10, "price": 20},
    {"name": "Chain Armor",   "max_hp_bonus": 25, "price": 50},
    {"name": "Plate Armor",   "max_hp_bonus": 50, "price": 100},
    {"name": "Dark Knight Armor",   "max_hp_bonus": 85, "price": 250},
]

WEAPONS = [
    {"name": "Iron Sword",  "damage_bonus": 5,  "price": 30},
    {"name": "Battle Axe",  "damage_bonus": 12, "price": 60},
    {"name": "Sword and Shield",  "damage_bonus": 25, "price": 150},
    {"name": "Excalibur",   "damage_bonus": 40, "price": 275},
]

BLACK_MARKET_ITEMS = [
    {"name": "Shadow Armor",   "type": "armor",   "max_hp_bonus": 150, "damage_bonus": 0,  "price": 500},
    {"name": "Death Blade",    "type": "weapon",  "max_hp_bonus": 0,   "damage_bonus": 60, "price": 600},
    {"name": "Elixir of Life", "type": "potion",  "max_hp_bonus": 0,   "damage_bonus": 0,  "price": 400, "hp_restore": 999},
    {"name": "Cursed Dice",    "type": "gamble",  "max_hp_bonus": 0,   "damage_bonus": 0,  "price": 100},
]

BOSS_TAUNTS = [
    "Is that all you've got?!",
    "You dare challenge ME?!",
    "You will never defeat me, mortal!",
    "I have crushed thousands stronger than you!",
    "Your weapons are nothing against my scales!",
    "You fight like a Goblin!",
    "Is that your best attack? How amusing...",
    "Foolish adventurer, you cannot win!",
]

POTIONS = [
    {"name": "Small Potion",    "hp_restore": 20,  "price": 15, "type": "heal"},
    {"name": "Medium Potion",   "hp_restore": 50,  "price": 35, "type": "heal"},
    {"name": "Large Potion",    "hp_restore": 100, "price": 60, "type": "heal"},
    {"name": "Strength Potion", "hp_restore": 0,   "price": 40, "type": "strength"},
]

SKILLS = [
    {"name": "Sharp Blade",  "special_bonus": 5,  "max_hp_bonus": 0,  "cost": 1, "level_req": 1},
    {"name": "Thick Skin",   "special_bonus": 0,  "max_hp_bonus": 10, "cost": 1, "level_req": 1},
    {"name": "Berserker",    "special_bonus": 15, "max_hp_bonus": 0,  "cost": 2, "level_req": 3},
    {"name": "Iron Will",    "special_bonus": 0, "max_hp_bonus": 25,  "cost": 2, "level_req": 3},
    {"name": "Dragon Slayer",    "special_bonus": 30, "max_hp_bonus": 0,  "cost": 2, "level_req": 5},
    {"name": "Fortress",    "special_bonus": 0, "max_hp_bonus": 50,  "cost": 2, "level_req": 5},

]

SYMBOLS = ["🍒", "🍋", "⭐", "💎"]

def init_stats():
    global stats
    stats["money"] = 100
    stats["hp"] = 100
    stats["max_hp"] = 100
    stats["xp"] = 0
    stats["armor"] = None
    stats["weapon"] = None
    stats["damage_bonus"] = 0
    stats["potions"] = {
        "Small Potion": 0,
        "Medium Potion": 0,
        "Large Potion": 0,
        "Strength Potion": 0,
    }
    stats["skill_points"] = 0
    stats["special_bonus"] = 0
    stats["unlocked_skills"] = []
    stats["kill_counter"] = {
        "Goblin": 0, "Orc": 0, "Dark Knight": 0, "Witch": 0,
        "Troll": 0, "Swamp Witch": 0, "Undead Knight": 0, "Banshee": 0,
        "Fire Demon": 0, "Lava Golem": 0, "Shadow Assassin": 0, "Phoenix": 0,
        "Dragon": 0, "Hydra": 0, "Titan": 0,
    }
    stats["world"] = 1
    stats["worlds_unlocked"] = 1
    stats["world_kills"] = 0


def show_stats():
    level = get_level()
    xp_in_level = stats["xp"] % 25

    print(f"{CYAN}{'═' * 40}{RESET}")
    print(f"  🧙  {BOLD}{stats['name']}{RESET}  —  {get_title()}  —  Level {level}")
    print(f"{CYAN}{'═' * 40}{RESET}")
    print(f"  HP  {GREEN}{hp_bar(stats['hp'], stats['max_hp'])}{RESET}")
    print(f"  XP  {BLUE}{xp_bar(xp_in_level, 25)}{RESET}")
    print(f"{CYAN}{'═' * 40}{RESET}")
    print(f"  💰  Money:         {YELLOW}{stats['money']}${RESET}")
    print(f"  ✨  Skill points:  {PURPLE}{stats['skill_points']}{RESET}")
    print(f"{CYAN}{'═' * 40}{RESET}")
    print(f"  ⚔   {stats['weapon'] if stats['weapon'] else 'No weapon'}")
    print(f"  🛡   {stats['armor'] if stats['armor'] else 'No armor'}")
    print(f"{CYAN}{'═' * 40}{RESET}")
    # show potions if player has any
    potions_owned = {k: v for k, v in stats['potions'].items() if v > 0}
    if potions_owned:
        print(f"  🧪  Potions:")
        for name, count in potions_owned.items():
            print(f"      {name}: {count}")
        print(f"{CYAN}{'═' * 40}{RESET}")


    kills = {k: v for k, v in stats["kill_counter"].items() if v > 0}
    if kills:
        print(f"  💀  Kills:")
        for enemy, count in kills.items():
            print(f"      {enemy}: {count}")
        print(f"{CYAN}{'═' * 40}{RESET}")

    print("")


def get_title():
    level = get_level()

    if stats["kill_counter"]["Titan"] > 0:
        return "🌋 Titan Slayer"
    elif stats["kill_counter"]["Hydra"] > 0:
        return "☠️ Hydra Slayer"
    elif stats["kill_counter"]["Dragon"] > 0:
        return "🐉 Dragon Slayer"
    elif stats["money"] >= 1000:
        return "💰 Millionaire"
    elif stats["world"] == 3:
        return "🌋 Volcano Walker"
    elif stats["world"] == 2:
        return "🌿 Swamp Walker"

    elif level >= 100:
        return "🌌 God"
    elif level >= 50:
        return "🌟 Immortal"
    elif level >= 40:
        return "⚡ Demigod"
    elif level >= 30:
        return "💀 Death Bringer"
    elif level >= 25:
        return "🔥 Warlord"
    elif level >= 20:
        return "👑 Legend"
    elif level >= 15:
        return "⚔️ Veteran"
    elif level >= 10:
        return "⚔  Champion"
    elif level >= 7:
        return "🛡  Warrior"
    elif level >= 4:
        return "🗡  Adventurer"
    elif level >= 2:
        return "🪖  Squire"
    else:
        return "👨‍🌾 Peasant"


def get_level():
    return stats["xp"] // 25 + 1


def game_menu():
    print(f"╔══════════════════════════════════╗")
    print(f"║     {YELLOW}⚔  WELCOME TO RPG GAME  ⚔{RESET}    ║")
    print(f"╠══════════════════════════════════╣")
    print(f"║  1. 🏋  Training Arena           ║")
    print(f"║  2. ⚔   Fight Arena              ║")
    print(f"║  3. 🍺  Pub                      ║")
    print(f"║  4. 🍷  Tavern                   ║")
    print(f"║  5. 🛏  Rest (Restore HP)        ║")
    print(f"║  6. 📊  Show Stats               ║")
    print(f"╠══════════════════════════════════╣")
    print(f"║  q. Quit                         ║")
    print(f"╚══════════════════════════════════╝")

    menu_choice()
    game()


def hp_bar(current, maximum):
    filled = int((current / maximum) * 20)
    bar = "█" * filled + "░" * (20 - filled)
    return f"[{bar}] {current}/{maximum}"


def xp_bar(current, maximum):
    filled = int((current / maximum) * 20)
    bar = "▰" * filled + "★" * (20 - filled)
    return f"[{bar}] {current}/{maximum}"


def show_combat_status(enemy):
    print(f"{CYAN}⚔  YOU{RESET}                    vs        {RED}{enemy['name'].upper()}{RESET}  ⚔")
    print(f"{GREEN}{hp_bar(stats['hp'], stats['max_hp'])}{RESET}    {RED}{hp_bar(enemy['hp'], enemy['max_hp'])}{RESET}")
    print("")


def start_fight():
    current_world = WORLDS[stats["world"] - 1]
    all_enemies = current_world["enemies"]

    if stats["world_kills"] >= 25:
        pool = all_enemies
    elif stats["world_kills"] >= 10:
        pool = all_enemies[:3]
    elif stats["world_kills"] >= 5:
        pool = all_enemies[:2]
    else:
        pool = all_enemies[:1]

    enemy = dict(random.choice(pool))
    special_uses = 2
    strength_active = False

    while True:
        defending = False
        show_combat_status(enemy)
        print("1. Attack")
        print("2. Defend")
        print(f"3. Special Attack ({special_uses} left)")
        print("4. Use Potion")
        print("5. Run")
        action = input("Choose: ")

        if action not in ["1", "2", "3", "4", "5"]:
            print("Invalid action!")
            continue

        if action == "1":
            damage = random.randint(8, 18) + stats["damage_bonus"]
            if strength_active:
                damage *= 2
                strength_active = False
                print(f"💪 Powered strike! You hit the {enemy['name']} for {damage} damage!")
            else:
                print(f"You hit the {enemy['name']} for {damage} damage!")
            enemy["hp"] -= damage
            enemy["hp"] = max(enemy["hp"], 0)

        elif action == "2":
            defending = True
            print("Brace yourself!")

        elif action == "3":
            if special_uses > 0:
                special_uses -= 1
                damage = random.randint(25, 40) + stats["special_bonus"]
                enemy["hp"] -= damage
                print(f"{CYAN}⚡ Special attack! You hit the {enemy['name']} for {damage} damage!{RESET}")
            else:
                print("No special uses left!")
                continue

        elif action == "4":
            print("== POTIONS ==")
            has_potions = False
            for i, potion in enumerate(POTIONS):
                owned = stats["potions"][potion["name"]]
                if owned > 0:
                    print(f"{i + 1}. {potion['name']} (owned: {owned})")
                    has_potions = True

            if not has_potions:
                print("You have no potions!")
                continue  #  skip enemy turn if no potions

            try:
                potion_choice = int(input("Choose potion: ")) - 1
                if potion_choice < 0 or potion_choice >= len(POTIONS):
                    raise ValueError
                selected = POTIONS[potion_choice]
            except ValueError:
                print("Invalid choice!")
                continue  # skip enemy turn on invalid input

            if stats["potions"][selected["name"]] <= 0:
                print("You don't have that potion!")
                continue  #  skip enemy turn

            # use the potion
            stats["potions"][selected["name"]] -= 1

            if selected["type"] == "heal":
                stats["hp"] = min(stats["hp"] + selected["hp_restore"], stats["max_hp"])
                print(f"You used a {selected['name']}! Restored {selected['hp_restore']} HP!")
            elif selected["type"] == "strength":
                strength_active = True
                print("💪 You feel your strength surge!")

                #/continue/ if you want to skip the enemy turn after potion use

        elif action == "5":
            print("You ran away!")
            show_fighting()
            return


        if enemy["hp"] <= 0:
            reward_money = random.randint(*enemy["reward_money"])
            reward_xp = random.randint(*enemy["reward_xp"])
            stats["money"] += reward_money
            stats["xp"] += reward_xp
            print(f"{GREEN}{BOLD}You won! You received {reward_money}$ and {reward_xp} XP!{RESET}")
            stats["kill_counter"][enemy["name"]] += 1
            stats["world_kills"] += 1

            if random.random() < enemy["drop_chance"]:
                stats["skill_points"] += 1
                print(f"{PURPLE}✨ The {enemy['name']} dropped a skill point!{RESET}")

            show_fighting()
            return

        dmg = random.randint(*enemy["attack"])
        if defending:
            dmg = dmg // 2
            print(f"Your guard absorbs the blow, you only take {dmg} damage!")
        else:
            print(f"The {enemy['name']} hits you for {dmg} damage!")

        stats["hp"] -= dmg
        stats["hp"] = max(stats["hp"], 0)


        if stats["hp"] <= 0:
            print(f"{RED}{BOLD}You have died!{RESET}")
            show_fighting()
            return


def start_training(enemy):
    while True:
        defending = False
        print(f"Your HP: {hp_bar(stats['hp'], stats['max_hp'])}")
        print(f"{enemy['name']} HP: {hp_bar(enemy['hp'], enemy['max_hp'])}")
        print("1. Attack")
        print("2. Defend")
        print("3. Run")
        action = input("Choose: ")

        if action not in ["1", "2", "3"]:
            print("Invalid choice!")
            continue

        if action == "1":
            damage = random.randint(8, 18) + stats["damage_bonus"]
            enemy["hp"] -= damage
            print(f"You hit the {enemy['name']} for {damage} damage!")

        elif action == "2":
            defending = True
            print("Brace yourself!")


        elif action == "3":
            print("You ran away!")
            show_training()
            return


        if enemy["hp"] <= 0:
            print(f"You defeated the dummy!")
            show_training()
            return

        dmg = random.randint(*enemy["attack"])
        if defending:
            dmg = dmg // 2
            print(f"Your guard absorbs the blow, you only take {dmg} damage!")
        else:
            print(f"The {enemy['name']} hits you for {dmg} damage!")

        stats["hp"] -= dmg

        if stats["hp"] <= 0:
            print("You have died!")
            show_training()
            return


def start_boss_fight():

    current_world = WORLDS[stats["world"] - 1]
    BOSS = dict(current_world["boss"])
    special_uses = 2
    strength_active = False
    boss_charging = False

    while True:
        defending = False
        show_combat_status(BOSS)
        print("1. Attack")
        print("2. Defend")
        print(f"3. Special Attack ({special_uses} left)")
        print("4. Use Potions")
        print("5. Run")
        action = input("Choose: ")

        if action not in ["1", "2", "3", "4", "5"]:
            print("Invalid action!")
            continue

        if action == "1":
            damage = random.randint(8, 18) + stats["damage_bonus"]
            if strength_active:
                damage *= 2
                strength_active = False
                print(f"💪 Powered strike! You hit for {damage} damage!")
            else:
                print(f"You hit the {BOSS['name']} for {damage} damage!")

            #  30% chance boss defends
            if random.random() < 0.3:
                damage = damage // 2
                print(f"{YELLOW}🛡 The {BOSS['name']} blocked your attack! Only {damage} damage got through!{RESET}")

            BOSS["hp"] -= damage
            BOSS["hp"] = max(BOSS["hp"], 0)

        elif action == "2":
            defending = True
            print("Brace yourself!")


        elif action == "3":
            if special_uses > 0:
                special_uses -= 1
                damage = random.randint(25, 40) + stats["special_bonus"]

                if random.random() < 0.3:
                    damage = damage // 2
                    print(f"{YELLOW}🛡 The {BOSS['name']} blocked your special! Only {damage} damage got through!{RESET}")

                BOSS["hp"] -= damage
                print(f"⚡ Special attack! You hit the {BOSS['name']} for {damage} damage!")
            else:
                print("No special uses left!")
                continue

        elif action == "4":
            # show available potions
            print("== POTIONS ==")
            has_potions = False
            for i, potion in enumerate(POTIONS):
                owned = stats["potions"][potion["name"]]
                if owned > 0:
                    print(f"{i + 1}. {potion['name']} (owned: {owned})")
                    has_potions = True

            if not has_potions:
                print("You have no potions!")
                continue  #  skip enemy turn if no potions

            try:
                potion_choice = int(input("Choose potion: ")) - 1
                if potion_choice < 0 or potion_choice >= len(POTIONS):
                    raise ValueError
                selected = POTIONS[potion_choice]
            except ValueError:
                print("Invalid choice!")
                continue  # skip enemy turn on invalid input

            if stats["potions"][selected["name"]] <= 0:
                print("You don't have that potion!")
                continue  #  skip enemy turn

            # use the potion
            stats["potions"][selected["name"]] -= 1

            if selected["type"] == "heal":
                stats["hp"] = min(stats["hp"] + selected["hp_restore"], stats["max_hp"])
                print(f"You used a {selected['name']}! Restored {selected['hp_restore']} HP!")
            elif selected["type"] == "strength":
                strength_active = True
                print("💪 You feel your strength surge!")

                #/continue/ if you want to skip the enemy turn after potion use


        elif action == "5":
            print("You ran away!")
            show_fighting()
            return


        if BOSS["hp"] <= 0:
            reward_money = random.randint(*BOSS["reward_money"])
            reward_xp = random.randint(*BOSS["reward_xp"])
            stats["money"] += reward_money
            stats["xp"] += reward_xp
            print(f"{GREEN}You defeated The BOSS! You received {reward_money}$ and {reward_xp} XP!{RESET}")
            stats["kill_counter"][BOSS["name"]] += 1

            if stats["world"] < len(WORLDS):
                stats["world"] += 1
                stats["world_kills"] = 0
                print(f"🌍 You unlocked {WORLDS[stats['world'] - 1]['name']}!")
            else:
                print(f"🏆 You have conquered all worlds!")

            show_fighting()
            return

        dmg = random.randint(*BOSS["attack"])
        if boss_charging:
            special = BOSS["special"]
            dmg = random.randint(*special["damage"])
            print(special["message"].format(dmg=dmg))
            boss_charging = False

        elif random.random() < 0.3:
            print(f"{YELLOW}⚠️ The {BOSS['name']} is preparing {BOSS['special']['name']}!{RESET}")
            boss_charging = True
            dmg = 0
        else:
            dmg = random.randint(*BOSS["attack"])
            print(f"The {BOSS['name']} attacks you for {dmg} damage!")

        if defending:
            dmg = dmg // 2
            print(f"Your guard absorbs the blow, you only take {dmg} damage!")

        stats["hp"] -= dmg
        stats["hp"] = max(stats["hp"], 0)

        print(random.choice(BOSS_TAUNTS))

        if stats["hp"] <= 0:
            print(f"{RED}You have been slain by the {BOSS['name']}!{RESET}")
            show_fighting()
            return


def show_pub():
    print(f"{GREEN}{'═' * 40}{RESET}")
    print(f"  🍺  {BOLD}PUB{RESET}")
    print(f"{GREEN}{'═' * 40}{RESET}")
    print(f"  1. 🍺  Buy beer ..... 2$ (+ 4HP)")
    print(f"  2. 🍲  Buy soup ..... 4$ (+ 8HP)")
    print(f"  3. 🍞  Buy bread .... 1$ (+ 2HP)")
    print("")
    print(f"  4. 🎰 Gambling ")
    if get_level() >= 8:
        print(f"  5. 🖤  ??? ")
    print(f"{GREEN}{'═' * 40}{RESET}")
    print(f"  q. Back to main menu")
    print(f"{GREEN}{'═' * 40}{RESET}")

    choice = input("Menu choice: ")
    if choice == "1":
        if stats["money"] - 2 >= 0:
            stats["money"] -= 2
            stats["hp"] = min(stats["hp"] + 4, stats["max_hp"])
            print("You bought beer! Adding 4 HP.")
            show_pub()
        else:
            print("Sorry, you don't have enough money!")
            show_pub()
    elif choice == "2":
        if stats["money"] - 4 >= 0:
            stats["money"] -= 4
            stats["hp"] = min(stats["hp"] + 8, stats["max_hp"])
            print("You bought soup! Adding 8 HP.")
            show_pub()
        else:
            print("Sorry, you don't have enough money!")
            show_pub()
    elif choice == "3":
        if stats["money"] - 1 >= 0:
            stats["money"] -= 1
            stats["hp"] = min(stats["hp"] + 2, stats["max_hp"])
            print("You bought bread! Adding 2 HP.")
            show_pub()
        else:
            print("Sorry, you don't have enough money!")
            show_pub()
    elif choice == "4":
        show_gambling()


    elif choice == "q":
        print("Thank you for shopping!")
        return

    elif choice == "5":
        if get_level() >= 8:
            show_black_market()

    else:
        print("Invalid choice!")
        show_pub()


def show_tavern():
    print(f"{PURPLE}{'═' * 40}{RESET}")
    print(f"  🍷  {BOLD}TAVERN{RESET}")
    print(f"{PURPLE}{'═' * 40}{RESET}")
    print(f"  1. 🛡  Armors")
    print(f"  2. ⚔  Weapons")
    print(f"  3. 🧪  Potions")
    print(f"  4. ✨  Skills")
    print(f"{PURPLE}{'═' * 40}{RESET}")
    print(f"  q. Back to main menu")
    print(f"{PURPLE}{'═' * 40}{RESET}")
    choice = input("Menu choice: ")

    if choice == "1":
        show_armors()

    elif choice == "2":
        show_weapons()

    elif choice == "3":
        show_potions()

    elif choice == "4":
        show_skills()

    elif choice == "q":
        print("Thank you for shopping!")
        return

    if choice not in ["1", "2", "3", "4", "q"]:
        print("Invalid choice")
        show_tavern()


def show_fighting():
    current_world = WORLDS[stats["world"] - 1]
    print(f"{RED}{'═' * 40}{RESET}")
    print(f"  ⚔  {BOLD}FIGHT ARENA{RESET}")
    print(f"{RED}{'═' * 40}{RESET}")
    print(f"  {current_world['emoji']}  Current World: {BOLD}{current_world['name']}{RESET}")
    print(f"  1. ⚔  Fight")
    print(f"  2. 🐉  Boss Fight")
    print(f"{RED}{'═' * 40}{RESET}")
    print(f"  q. Back to main menu")
    print(f"{RED}{'═' * 40}{RESET}")

    choice = input("Menu choice: ")
    if choice == "1":
        if stats["hp"] <= 0:
            print("You are dead! Visit the put to recover some HP first.")
        else:
            start_fight()

    elif choice == "2":
        if stats["xp"] < 250:
            print("You are not strong enough yet!")
        else:
            start_boss_fight()

    elif choice == "q":
        print("Thank you for fighting!")
        return
    else:
        print("Invalid choice")
        show_fighting()


def show_training():
    real_hp = stats["hp"]
    stats["hp"] = stats["max_hp"]
    print(f"{YELLOW}{'═' * 40}{RESET}")
    print(f"  🏋  {BOLD}TRAINING ARENA{RESET}")
    print(f"{YELLOW}{'═' * 40}{RESET}")
    print(f"  1. 🤺  Fight Dummy 1 (easy)")
    print(f"  2. 🤺  Fight Dummy 2 (medium)")
    print(f"  3. 🤺  Fight Dummy 3 (hard)")
    print(f"{YELLOW}{'═' * 40}{RESET}")
    print(f"  q. Back to main menu")
    print(f"{YELLOW}{'═' * 40}{RESET}")

    choice = input("Menu choice: ")

    if choice == "1":
        start_training(dict(TRAINING_DUMMIES[0]))
        stats["hp"] = real_hp
    elif choice == "2":
        start_training(dict(TRAINING_DUMMIES[1]))
        stats["hp"] = real_hp
    elif choice == "3":
        start_training(dict(TRAINING_DUMMIES[2]))
        stats["hp"] = real_hp
    elif choice == "q":
        stats["hp"] = real_hp
        return
    else:
        stats["hp"] = real_hp
        show_training()


def show_armors():
    print("== ARMORS ==")
    for i, armor in enumerate(ARMORS):
        print(f"{i + 1}. {armor['name']} ... {armor['price']}$ (+{armor['max_hp_bonus']} max HP)")
    print("------Exit to main menu-----")
    print("")
    choice = input("Menu choice: ")

    if choice == "q":
        show_tavern()
        return

    try:
        index = int(choice) - 1
        if index < 0 or index >= len(ARMORS):
            raise ValueError
        selected = ARMORS[index]
    except ValueError:
        print("Invalid choice!")
        print("")
        show_armors()
        return

    if stats["armor"] == selected["name"]:
        print("You already own this armor!")
    elif stats["money"] < selected["price"]:
        print("You don't have enough money!")
        print("")
    else:
        if stats["armor"] is not None:
            old_armor = next(a for a in ARMORS if a["name"] == stats["armor"])
            stats["max_hp"] -= old_armor["max_hp_bonus"]
            stats["hp"] = min(stats["hp"], stats["max_hp"])

        stats["money"] -= selected["price"]
        stats["max_hp"] += selected["max_hp_bonus"]
        stats["hp"] = min(stats["hp"] + selected["max_hp_bonus"], stats["max_hp"])
        stats["armor"] = selected["name"]
        print(f"You bought {selected['name']}! +{selected['max_hp_bonus']} max HP!")
        print("")

    show_armors()


def show_weapons():
    print("== WEAPONS ==")
    for i, weapon in enumerate(WEAPONS):
        print(f"{i + 1}. {weapon['name']} ... {weapon['price']}$ (+{weapon['damage_bonus']} damage)")
    print("------Exit to main menu-----")
    print("")

    choice = input("Menu choice: ")

    if choice == "q":
        show_tavern()
        return

    try:
        index = int(choice) - 1
        if index < 0 or index >= len(WEAPONS):
            raise ValueError
        selected = WEAPONS[index]
    except ValueError:
        print("Invalid choice!")
        print("")
        show_weapons()
        return

    if stats["weapon"] == selected["name"]:
        print("You already own this weapon!")
    elif stats["money"] < selected["price"]:
        print("You don't have enough money!")
        print("")
    else:
        stats["money"] -= selected["price"]
        stats["damage_bonus"] = selected["damage_bonus"]  # replaces old bonus
        stats["weapon"] = selected["name"]  # track what's equipped
        print(f"You bought {selected['name']}! +{selected['damage_bonus']} damage!")
        print("")

    show_weapons()


def show_potions():
    print("== POTIONS ==")
    show_stats()
    for i, potion in enumerate(POTIONS):
        owned = stats["potions"][potion["name"]]
        print(f"{i + 1}. {potion['name']} ... {potion['price']}$ (owned: {owned})")
    print("------Exit to main menu-----")
    print("")

    choice = input("Menu choice: ")

    if choice == "q":
        show_tavern()
        return

    try:
        index = int(choice) - 1
        if index < 0 or index >= len(POTIONS):
            raise ValueError
        selected = POTIONS[index]
    except ValueError:
        print("Invalid choice!")
        show_potions()
        return

    if stats["money"] < selected["price"]:
        print("You don't have enough money!")
    else:
        stats["money"] -= selected["price"]
        stats["potions"][selected["name"]] += 1
        print(f"You bought a {selected['name']}!")

    show_potions()


def show_rest():
    rest_cost = 20 if stats["money"] >= 20 else 0

    print(f"{CYAN}{'═' * 40}{RESET}")
    print(f"  🛏  {BOLD}REST{RESET}")
    print(f"{CYAN}{'═' * 40}{RESET}")
    print(f"  Current HP: {hp_bar(stats['hp'], stats['max_hp'])}")
    if rest_cost == 0:
        print(f"  Cost to rest: {GREEN}FREE (you're broke!){RESET}")
    else:
        print(f"  Cost to rest: {YELLOW}{rest_cost}${RESET}")
    print(f"{CYAN}{'═' * 40}{RESET}")
    print(f"  1. Rest")
    print(f"  q. Back")
    print(f"{CYAN}{'═' * 40}{RESET}")

    choice = input("Menu choice: ")
    if choice == "1":
        if stats["money"] < rest_cost:
            print(f"{RED}You don't have enough money!{RESET}")
        elif stats["hp"] == stats["max_hp"]:
            print("You are already at full HP!")
        else:
            stats["money"] -= rest_cost
            stats["hp"] = stats["max_hp"]
            print(f"{GREEN}You rest and restore all your HP!{RESET}")
    elif choice == "q":
        return
    else:
        print("Invalid choice!")
        show_rest()


def show_black_market():
    print(f"{PURPLE}{'═' * 40}{RESET}")
    print(f"  🖤  {BOLD}BLACK MARKET{RESET}")
    print(f"{PURPLE}{'═' * 40}{RESET}")
    for i, item in enumerate(BLACK_MARKET_ITEMS):
        print(f"  {i+1}. {item['name']} ... {item['price']}$")
    print(f"{PURPLE}{'═' * 40}{RESET}")
    print(f"  q. Back")
    print(f"{PURPLE}{'═' * 40}{RESET}")

    choice = input("Menu choice: ")

    if choice == "q":
        show_pub()
        return

    try:
        index = int(choice) - 1
        if index < 0 or index >= len(BLACK_MARKET_ITEMS):
            raise ValueError
        selected = BLACK_MARKET_ITEMS[index]
    except ValueError:
        print("Invalid choice!")
        show_black_market()
        return

    if stats["money"] < selected["price"]:
        print(f"{RED}You don't have enough money!{RESET}")
    else:
        stats["money"] -= selected["price"]

        if selected["type"] == "armor":
            if stats["armor"] is not None:
                all_armors = ARMORS + [i for i in BLACK_MARKET_ITEMS if i["type"] == "armor"]
                old_armor = next(a for a in all_armors if a["name"] == stats["armor"])
                stats["max_hp"] -= old_armor["max_hp_bonus"]
                stats["hp"] = min(stats["hp"], stats["max_hp"])
            stats["max_hp"] += selected["max_hp_bonus"]
            stats["hp"] = min(stats["hp"] + selected["max_hp_bonus"], stats["max_hp"])
            stats["armor"] = selected["name"]
            print(f"{GREEN}You bought {selected['name']}! +{selected['max_hp_bonus']} max HP!{RESET}")

        elif selected["type"] == "weapon":
            stats["damage_bonus"] = selected["damage_bonus"]
            stats["weapon"] = selected["name"]
            print(f"{GREEN}You bought {selected['name']}! +{selected['damage_bonus']} damage!{RESET}")

        elif selected["type"] == "potion":
            stats["potions"]["Large Potion"] += 1  # 👈 treat as large potion
            print(f"{GREEN}You bought an Elixir of Life!{RESET}")

        elif selected["type"] == "gamble":
            print(f"{YELLOW}You roll the cursed dice...{RESET}")
            if random.random() < 0.5:
                winnings = stats["money"]
                stats["money"] += winnings
                print(f"{GREEN}LUCKY! You doubled your money! +{winnings}${RESET}")
            else:
                lost = stats["money"] // 2
                stats["money"] -= lost
                print(f"{RED}CURSED! You lost half your money! -{lost}${RESET}")

    show_black_market()


def slot_machine():
    print("== SLOT MACHINE ==")
    show_stats()
    print("")
    print("Press 'q' to go back or Enter to play: ")
    print("")

    choice = input()
    if choice == "q":
        show_gambling()
        return

    try:
        bet = int(input("Enter bet: "))
        if bet <= 0 or bet > stats["money"]:
            print("Invalid bet!")
            slot_machine()
            return
    except ValueError:
        print("Invalid bet!")
        slot_machine()
        return

    s1 = random.choice(SYMBOLS)
    s2 = random.choice(SYMBOLS)
    s3 = random.choice(SYMBOLS)
    print(f"🎰 Spinning...")
    print(f"[ {s1} | {s2} | {s3} ]")

    if s1 == s2 == s3:
        winnings = bet * 4
        stats["money"] += winnings
        print(f"JACKPOT! You won {winnings}$!")
    elif s1 == s2 or s2 == s3 or s1 == s3:
        winnings = bet * 1
        stats["money"] += winnings
        print(f"Two in a row! You won {winnings}$!")
    else:
        stats["money"] -= bet
        print(f"No match! You lost {bet}$!")

    show_gambling()


def show_gambling():
    print("== GAMBLING ==")
    show_stats()
    print("1. Coin Flip")
    print("2. Slot Machine")
    print("--------Exit to main menu-----")

    choice = input("Menu choice: ")

    if choice == "1":
        coin_flip()
    elif choice == "2":
        slot_machine()
    elif choice == "q":
        show_pub()
    else:
        print("Invalid choice!")
        show_gambling()


def coin_flip():
    print("== COIN FLIP ==")
    show_stats()
    print("")
    print("Press 'q' to go back or Enter to play: ")
    print("")

    choice = input()
    if choice == "q":
        show_gambling()
        return

    try:
        bet = int(input("Enter bet: "))
        if bet <= 0 or bet > stats["money"]:
            print("Invalid bet!")
            coin_flip()
            return
    except ValueError:
        print("Invalid bet!")
        coin_flip()
        return

    choice = input("Heads or Tails? (h/t): ").lower()
    if choice not in ["h", "t"]:
        print("Invalid choice!")
        coin_flip()
        return

    result = random.choice(["h", "t"])
    print(f"🪙 Flipping...")

    if result == "h":
        print("Its HEADS!")
    else:
        print("Its TAILS!")

    if choice == result:
        stats["money"] += bet
        print(f"You won {bet}$!")
    else:
        stats["money"] -= bet
        print(f"You lost {bet}$!")

    show_gambling()


def show_skills():
    level = get_level()
    print("== SKILL TREE ==")
    print(f"Skill points: {stats['skill_points']}")
    print("")

    def skill_status(skill):
        if skill["name"] in stats["unlocked_skills"]:
            return "✅ UNLOCKED"
        elif level < skill["level_req"]:
            return f"🔒 Requires level {skill['level_req']}"
        else:
            return f"{skill['cost']} point(s)"

    print("├── Tier 1 (Level 1)")
    print(f"│   ├── 1. Sharp Blade   — +5 special damage  [{skill_status(SKILLS[0])}]")
    print(f"│   └── 2. Thick Skin    — +10 max HP         [{skill_status(SKILLS[1])}]")
    print("├── Tier 2 (Level 3)")
    print(f"│   ├── 3. Berserker     — +15 special damage [{skill_status(SKILLS[2])}]")
    print(f"│   └── 4. Iron Will     — +25 max HP         [{skill_status(SKILLS[3])}]")
    print("└── Tier 3 (Level 5)")
    print(f"    ├── 5. Dragon Slayer — +30 special damage [{skill_status(SKILLS[4])}]")
    print(f"    └── 6. Fortress      — +50 max HP         [{skill_status(SKILLS[5])}]")
    print("")

    print("------Exit to main menu-----")
    choice = input("Menu choice: ")

    if choice == "q":
        show_tavern()
        return

    if choice not in ["1", "2", "3", "4", "5", "6", "q"]:
        print("Invalid choice!")
        show_skills()
        return

    try:
        index = int(choice) - 1
        if index < 0 or index >= len(SKILLS):
            raise IndexError
        selected = SKILLS[index]
    except IndexError:
        print("Invalid choice!")
        show_skills()
        return

    if selected["name"] in stats["unlocked_skills"]:
        print("You already have this skill!")
    elif get_level() < selected["level_req"]:
        print(f"You need to be level {selected['level_req']} to unlock this!")
    elif stats["skill_points"] < selected["cost"]:
        print("You don't have enough skill points!")
    else:
        stats["skill_points"] -= selected["cost"]
        stats["unlocked_skills"].append(selected["name"])
        stats["special_bonus"] += selected["special_bonus"]
        stats["max_hp"] += selected["max_hp_bonus"]
        stats["hp"] = min(stats["hp"] + selected["max_hp_bonus"], stats["max_hp"])
        print(f"✅ {selected['name']} unlocked!")

    show_skills()


def animate_loading(message, delay=0.5):
    for i in range(3):
        print(f"\r{message}{'.' * (i+1)}   ", end="", flush=True)
        time.sleep(delay)
    print()


def menu_choice():
    choice = input("Menu choice: ")

    if choice == "1":
        animate_loading("Entering the Training Arena")
        show_training()
    elif choice == "2":
        animate_loading("Entering the Fighting Arena")
        show_fighting()
    elif choice == "3":
        animate_loading("Entering the Pub")
        show_pub()
    elif choice == "4":
        animate_loading("Entering the Tavern")
        show_tavern()
    elif choice == "5":
        show_rest()
    elif choice == "6":
        show_stats()
    elif choice == "q":
        confirm = input("Are you sure you want to quit? (y/n): ")
        if confirm.lower() == "y":
            print("Thank you for playing!")
            exit()
        else:
            game_menu()
    else:
        print("Invalid choice")


def game():
    game_menu()


def init():
    init_stats()
    stats["name"] = input("Enter your username: ")
    print(f"Welcome, {stats['name']}!")
    game()


init()