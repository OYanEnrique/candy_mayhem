from random import randint, choices, choice
from entities.character import BaseCharacter
from entities.attack import Attack
from items.potion import Potion
from gacha.gacha import Gacha, Rarity

common = Rarity('common', 95)
rare = Rarity('rare', 4)
epic = Rarity('epic', 0.9)
mythic = Rarity('mythic', 0.1)

boss_pool = [BaseCharacter('Jawbreaking Gobstopper', 22, [Attack("Jawbreaker Crush", 4, 2, 0)], nickname = "enemy", items = None, sugar = randint(4, 5), enemy_type = 'Boss', rarity = common), 
            BaseCharacter("Boiling-Caramel Chocolate Fountain", 22, [Attack("Caramel Inferno", 5, 2, 0)], nickname = "enemy", items = None, sugar = randint(4, 5), enemy_type = 'Boss', rarity = common),
            BaseCharacter("Extra-Dark Chocolate Bar", 22, [Attack("Chocolate Cataclysm", 6, 2, 0)], nickname = "enemy", items = None, sugar = randint(5, 6), enemy_type = 'Boss', rarity = rare),
            BaseCharacter("Sugar-Crusted Cotton Candy Cloud", 22, [Attack("Sugar Avalanche", 7, 2, 0)], nickname = "enemy", items = None, sugar = randint(5, 6), enemy_type = 'Boss', rarity = rare),
            BaseCharacter("Espresso-Infused Tiramisu", 22, [Attack("Tiramisu Impact", 8, 2, 0)], nickname = "enemy", items = None, sugar = randint(6, 8), enemy_type = 'Boss', rarity = epic),

            BaseCharacter("Overstuffed Matcha Daifuku", 23, [Attack("Matcha Explosion", 9, 1, 0)], nickname = "enemy", items = None, sugar = 10, enemy_type = 'Boss', rarity = mythic)
             ]

enemy_pool = [
            BaseCharacter("Bitter Truffle", 6, [Attack("Truffle Bomb", 1, 1, 0)], nickname = "enemy", items = None, sugar = randint(1, 2), enemy_type = 'Enemy', rarity = common),
            BaseCharacter("Melted Chocolate", 8, [Attack("Chocolate Splash", 1, 1, 0)], nickname = "enemy", items = None, sugar = randint(1, 2), enemy_type = 'Enemy', rarity = common),
            BaseCharacter("Salted Caramel", 10, [Attack("Salted Caramel Shot", 2, 1, 0)], nickname = "enemy", items = None, sugar = randint(1, 2), enemy_type = 'Enemy', rarity = common),
            BaseCharacter("Burnt Toffee", 12, [Attack("Toffee Scorch", 2, 1, 0)], nickname = "enemy", items = None, sugar = randint(1, 2), enemy_type = 'Enemy', rarity = common),

            BaseCharacter("Sticky Taffy", 12, [Attack("Taffy Trap", 3, 1, 0)], nickname = "enemy", items = None, sugar = randint(1, 2), enemy_type = 'Enemy', rarity = common),
            BaseCharacter("Crunchy Brittle", 12, [Attack("Brittle Smash", 3, 1, 0)], nickname = "enemy", items = None, sugar = randint(1, 2), enemy_type = 'Enemy', rarity = common),
            BaseCharacter("Sour Gummy", 12, [Attack("Sour Burst", 3, 1, 0)], nickname = "enemy", items = None, sugar = randint(1, 2), enemy_type = 'Enemy', rarity = common),
            BaseCharacter("Crushed Bonbon", 12, [Attack("Bonbon Barrage", 3, 1, 0)], nickname = "enemy", items = None, sugar = randint(1, 2), enemy_type = 'Enemy', rarity = common),

            BaseCharacter("Frosted Cupcake", 12, [Attack("Frosting Blast", 4, 2, 0)], nickname = "enemy", items = None, sugar = randint(2, 3), enemy_type = 'Enemy', rarity = rare),
            BaseCharacter("Glazed Donut", 12, [Attack("Glaze Strike", 4, 2, 0)], nickname = "enemy", items = None, sugar = randint(2, 3), enemy_type = 'Enemy', rarity = rare),
            BaseCharacter("Caramelized Apple Tart", 12, [Attack("Caramel Flare", 4, 2, 0)], nickname = "enemy", items = None, sugar = randint(2, 3), enemy_type = 'Enemy', rarity = rare),
            BaseCharacter("Spiced Ginger Cookie", 12, [Attack("Spice Storm", 4, 2, 0)], nickname = "enemy", items = None, sugar = randint(2, 3), enemy_type = 'Enemy', rarity = rare),

            BaseCharacter("Rotten Jelly", 12, [Attack("Jelly Ooze", 5, 2, 0)], nickname = "enemy", items = None, sugar = randint(2, 3), enemy_type = 'Enemy', rarity = rare),
            BaseCharacter("Moldy Muffin", 12, [Attack("Mold Cloud", 5, 2, 0)], nickname = "enemy", items = None, sugar = randint(2, 3), enemy_type = 'Enemy', rarity = rare),
            BaseCharacter("Stale Biscuit", 12, [Attack("Biscuit Barrage", 5, 2, 0)], nickname = "enemy", items = None, sugar = randint(2, 3), enemy_type = 'Enemy', rarity = rare),
            BaseCharacter("Soggy Wafer", 12, [Attack("Wafer Flood", 5, 2, 0)], nickname = "enemy", items = None, sugar = randint(2, 3), enemy_type = 'Enemy', rarity = rare),

            BaseCharacter("Charred Marshmallow", 12, [Attack("Marshmallow Torch", 4, 1, 0)], nickname = "enemy", items = None, sugar = randint(3, 5), enemy_type = 'Enemy', rarity = epic),
            BaseCharacter("Crispy Churro", 12, [Attack("Cinnamon Crunch", 4, 1, 0)], nickname = "enemy", items = None, sugar = randint(3, 5), enemy_type = 'Enemy', rarity = epic),
            BaseCharacter("Gooey Brownie", 12, [Attack("Brownie Sludge", 5, 1, 0)], nickname = "enemy", items = None, sugar = randint(3, 5), enemy_type = 'Enemy', rarity = epic),
            BaseCharacter("Tart Lemon Sorbet", 12, [Attack("Citrus Blast", 5, 1, 0)], nickname = "enemy", items = None, sugar = randint(3, 5), enemy_type = 'Enemy', rarity = epic),

            BaseCharacter("Hard-Crack Caramel Apple", 13, [Attack("Candy Shatter", 6, 1, 0)], nickname = "enemy", items = None, sugar = 10, enemy_type = 'Enemy', rarity = mythic),



    
]

boss_adjectives = [
                "Giant",
                "Triple-Dipped",
                "Double-Stuffed",
                "Overstuffed",
                "King-Size",
                "Fun-Size-Not",
                "Super-Sized",
                "Jawbreaking",
                "Tooth-Rotting",
                "Sugar-Crusted",
                "Deep-Fried",
                "Dark-Roasted",
                "Extra-Dark",
                "Bittersweet",
                "Boiled-Over",
                "Flambéed",
                "Torched",
                "Brulee'd",
                "Caramel-Encased",
                "Fudge-Smothered",
                "Syrup-Drenched",
                "Glaze-Armored",
                "Brittle-Plated",
                "Sprinkle-Encrusted",
                "Sugar-Rush",
                "Hyper-Sweet",
                "Cloying",
                "Decadent",
                "Sinful",
                "Rich",
                "Triple-Layer",
                "Five-Tier",
                "Slab-Cut",
                "Brick-Dense",
                "Rock-Hard",
                "Petrified-Sugar",
                "Boiling-Caramel",
                "Molten-Core",
                "Oozing",
                "Over-Whipped",
                "Fermented",
                "Over-Spiced",
                "Cinnamon-Blasted",
                "Mint-Blasted",
                "Espresso-Infused",
                "Liquor-Soaked",
                "Frosted-Over",
                "Sub-Zero",
                "Crystallized",
                "Grand-Batch",
            ]
    
boss_sweets = [
            "Chocolate Bar",
            "Layer Cake",
            "Wedding Cake",
            "Fruitcake",
            "Cheesecake",
            "Ice Cream Cake",
            "Bundt Cake",
            "Swiss Roll",
            "Yule Log",
            "Gingerbread House",
            "Gingerbread Golem",
            "Candy Castle",
            "Sugar Fortress",
            "Cotton Candy Cloud",
            "Jawbreaker",
            "Gobstopper",
            "Candy Cane",
            "Caramel Apple",
            "Chocolate Fountain",
            "Banana Split",
            "Root Beer Float",
            "Milkshake",
            "Hot Fudge Sundae",
            "Trifle",
            "Tiramisu",
            "Mille-Feuille",
            "Croquembouche",
            "Pavlova",
            "Baked Alaska",
            "Creme Brulee",
            "Flan",
            "Pumpkin Pie",
            "Apple Pie",
            "Pecan Pie",
            "Cherry Pie",
            "Tart Tower",
            "Donut Stack",
            "Waffle Stack",
            "Pancake Stack",
            "Churro Coil",
            "Pretzel Knot",
            "Cookie Monster",
            "Fudge Block",
            "Nougat Slab",
            "Brittle Monolith",
            "Toffee Titan",
            "Licorice Wyrm",
            "Gummy Bear",
            "Jelly Cube",
            "Marshmallow King",
            ]

adjectives = [
        "Salted",
        "Burnt",
        "Sticky",
        "Crunchy",
        "Sour",
        "Bitter",
        "Melted",
        "Crushed",
        "Frosted",
        "Glazed",
        "Caramelized",
        "Spiced",
        "Rotten",
        "Moldy",
        "Stale",
        "Soggy",
        "Charred",
        "Crispy",
        "Gooey",
        "Chewy",
        "Fizzy",
        "Tart",
        "Tangy",
        "Spicy",
        "Chilled",
        "Frozen",
        "Molten",
        "Roasted",
        "Toasted",
        "Whipped",
        "Curdled",
        "Gritty",
        "Hollow",
        "Cracked",
        "Shattered",
        "Dipped",
        "Sprinkled",
        "Stuffed",
        "Twisted",
        "Syrupy",
        "Flaky",
        "Puffy",
        "Dense",
        "Bland",
        "Spoiled",
        "Scorched",
        "Candied",
        "Dusted",
        "Swirled",
        "Bite-Sized",
    ]

sweets = [
        "Toffee",
        "Fudge",
        "Truffle",
        "Gummy",
        "Drop",
        "Caramel",
        "Marshmallow",
        "Meringue",
        "Macaron",
        "Brownie",
        "Pudding",
        "Custard",
        "Tart",
        "Nougat",
        "Brittle",
        "Bark",
        "Lozenge",
        "Jelly",
        "Jam",
        "Syrup",
        "Glaze",
        "Icing",
        "Praline",
        "Bonbon",
        "Lollipop",
        "Popsicle",
        "Sorbet",
        "Gelato",
        "Cupcake",
        "Muffin",
        "Cookie",
        "Wafer",
        "Biscuit",
        "Churro",
        "Donut",
        "Eclair",
        "Profiterole",
        "Cannoli",
        "Strudel",
        "Scone",
        "Waffle",
        "Crepe",
        "Mousse",
        "Parfait",
        "Sundae",
        "Cobbler",
        "Crumble",
        "Ganache",
        "Taffy",
        "Licorice",
    ]

atk_adjectives = [
    "Sugary", "Creamy", "Caramelized", "Chocolatey", "Fruity",
    "Honeyed", "Buttery", "Glazed", "Crunchy", "Chewy",
    "Sticky", "Fluffy", "Velvety", "Silky", "Crispy",
    "Gooey", "Melty", "Candied", "Frosted", "Toasted",
    "Golden", "Decadent", "Luscious", "Tangy", "Zesty",
    "Minty", "Nutty", "Vanilla", "Cocoa", "Powdered",
    "Whipped", "Syrupy", "Fudgy", "Molten", "Caramel",
    "Sugared", "Glittery", "Jellied", "Marshmallowy", "Praline",
    "Toffeed", "Cinnamony", "Butterscotch", "Nougatty", "Meringued",
    "Sprinkled", "Drizzled", "Iced", "Puffy", "Sweetened"
]


atk_names = attacks = [
    "Punch", "Strike", "Slam", "Smash", "Blast",
    "Burst", "Rush", "Crash", "Slash", "Thrust",
    "Cannon", "Beam", "Shot", "Barrage", "Volley",
    "Whip", "Lash", "Pierce", "Jab", "Uppercut",
    "Tornado", "Cyclone", "Tempest", "Hurricane", "Quake",
    "Explosion", "Detonation", "Eruption", "Avalanche", "Storm",
    "Flurry", "Frenzy", "Onslaught", "Rampage", "Impact",
    "Crusher", "Breaker", "Shatter", "Slammer", "Launcher",
    "Spiral", "Whirlwind", "Inferno", "Cataclysm", "Devastation",
    "Ricochet", "Boomerang", "Pummel", "Ambush", "Overload"
]

def gen_name(adjectives, sweets):
    return f"{choice(adjectives)} {choice(sweets)}"

def find_enemy(enemy_name, multiplier_hp, multiplier_damage, atk_name, sugar):
    '''
    encontra um inimigo aleatório.
    '''
    return BaseCharacter(enemy_name, multiplier_hp, [Attack(atk_name, multiplier_damage, 1, 0)], "enemy", sugar=sugar)
    #return BaseCharacter(enemy_name, 5+2 *(level-1), [Attack("Salt Drop", 1+(level - 1) // 2, 1, 0)], "enemy")

def explore(player, level):
    '''
    solicita uma exploração.
    '''
    event = generate_event()
    if event == "nothing":
        print("Nenhum inimigo encontrado. Continue explorando.")
        return
    elif event == "item":
        item = find_item(player)
        player.items.append(item)
        print(f"Você encontrou o item {item.name}!")
        return
    elif event == "attack":
        choose_atk(player)
    else:
        return gacha_enemy(enemy_pool, level)

def generate_event():
    '''
    gera um evento aleatório.
    '''
    enemy_rarity = Rarity("enemy", 50)
    item_rarity = Rarity("item", 30)
    attack_rarity = Rarity("attack", 15)
    nothing_rarity = Rarity("nothing", 5)
    event_rarity = choices([enemy_rarity, item_rarity, attack_rarity, nothing_rarity], weights=[50, 30, 15, 5], k=1)[0]
    return event_rarity.name

def find_item(player):
    '''
    encontra um item aleatório.
    '''
    potions_pool = [Potion("Ambrosia of the Sugar Gods", player.max_hp, mythic), 
                    Potion("Eternal Dulce de Leche", player.max_hp, mythic), 
                    Potion("Celestial Baklava Elixir", player.max_hp, mythic), 
                    Potion("Divine Honeycake Nectar", player.max_hp, mythic), 
                    Potion("Philosopher's Bonbon", player.max_hp, mythic), 
                    
                    Potion("Black Forest Elixir", player.max_hp//2, epic), 
                    Potion("Pistachio Nectar", player.max_hp//2, epic),
                    Potion("Velvet Truffle Essence", player.max_hp//2, epic),
                    Potion("Golden Baklava Brew", player.max_hp//2, epic),
                    Potion("Raspberry Soufflé Tonic", player.max_hp//2, epic),

                    Potion("Praline Elixir", player.max_hp//3, rare),
                    Potion("Butterscotch Tonic", player.max_hp//3, rare),
                    Potion("Macaron Essence", player.max_hp//3, rare),
                    Potion("Rock Candy Brew", player.max_hp//3, rare),
                    Potion("Honeycomb Draught", player.max_hp//3, rare),

                    Potion("Jellybean Tonic", player.max_hp//4, common),
                    Potion("Gumdrop Elixir", player.max_hp//4, common),
                    Potion("Marzipan Brew", player.max_hp//4, common),
                    Potion("Lemon Drop Potion", player.max_hp//4, common),
                    Potion("Sugarcube Draught", player.max_hp//4, common),]
    
    
    gacha_potions = Gacha(potions_pool)
    return gacha_potions.pull()
    

def find_attack():
    '''
    encontra um novo ataque aleatório.
    '''
    attacks_pool = [Attack("Sugar Rush", 2, 1, 0, 'common', common), Attack("Candy Cane Strike", 3, 1, 0, 'common', common),
               Attack("Sticky Sugar", 4, 2, 0, 'rare', rare), Attack("Coffee Strike", 5, 2, 0, 'rare', rare),
               Attack("Caramel Crush", 6, 3, 0, 'epic', epic), Attack("Chocolate Bomb", 7, 3, 0, 'epic', epic),
               Attack("Marshmallow Meteor", 8, 1, 0, 'mythic', mythic), Attack("Chocolate Tsunami", 9, 1, 0, 'mythic', mythic)]
    gacha_atks = Gacha(attacks_pool)
    return gacha_atks.pull()

def gacha_enemy(pool, level):
    gacha_enemy = Gacha(pool)
    enemy = gacha_enemy.pull()
    if enemy.enemy_type == 'Boss':
        enemy.max_hp += 2 * (level - 5)
        enemy.hp = enemy.max_hp
        enemy.attack[0].damage += int(0.20 * (level - 5))
    else:
        enemy.max_hp += (level - 1)
        enemy.hp = enemy.max_hp
        enemy.attack[0].damage += int(0.15 * (level - 1))
    return enemy

def choose_atk(player):
        attack = find_attack()
        substitute_attack = input(f"Você encontrou o ataque {attack}, da raridade {attack.category}! Deseja substituir um ataque existente? (s/n): ")
        if substitute_attack.lower() == 's':
            print("Ataques atuais:")
            for i, atk in enumerate(player.attack, 1):
                print(f"{i}. {atk.name} (Dano: {atk.damage}, Cooldown: {atk.cooldown})")
            try:
                atk_choice = int(input("Escolha um ataque para substituir (1-2): ")) - 1
                if atk_choice < 0 or atk_choice >= len(player.attack):
                    print("Opção de ataque inválida. Tente novamente entre as opções disponíveis.")
                    return
                print(f"Você substituiu o ataque {player.attack[atk_choice].name} pelo ataque {attack.name}!")
                player.attack[atk_choice] = attack
            except ValueError:
                print("Opção inválida. Tente novamente.")
                return

def sugar_pull(player):
    print("===== Confeitaria =====")
    print(f"Você tem {player.sugar} de açúcar\n(açúcar é obtido ao derrotar inimigos).")
    if player.sugar > 0:
        try:
            decision = input("Você deseja gastar 1 de açúcar para puxar um ataque aleatório? (s/n): ")
            if decision.lower() == 's':
                player.sugar -= 1
                print(f"Você gastou 1 de açúcar. Açúcar restante: {player.sugar}")
                choose_atk(player)
                return
            else:
                print("Você decidiu não gastar açúcar.")
                return
        except ValueError:
            print("Opção inválida. Tente novamente.")
            return
    else:
        print("Você não tem açúcar suficiente para puxar um ataque.")
        return
