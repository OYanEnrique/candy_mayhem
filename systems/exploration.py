from random import randint, choices, choice
from entities.character import BaseCharacter
from entities.attack import Attack
from items.potion import Potion

def boss_name():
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
    return f"{choice(boss_adjectives)} {choice(boss_sweets)}"

def enemy_name():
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
    return f"{choice(adjectives)} {choice(sweets)}"

def find_enemy(level, enemy_name):
    '''
    encontra um inimigo aleatório.
    '''
    return BaseCharacter(enemy_name, 5+2 *(level-1), [Attack("Salt Drop", 1+(level - 1) // 2, 1, 0)], "enemy")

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
    else:
        return find_enemy(level, enemy_name())

def generate_event():
    '''
    gera um evento aleatório.
    '''
    random_event = randint(0, 3)
    if random_event == 0:
        return "enemy"
    elif random_event == 1:
        return "item"
    elif random_event == 2:
        return "attack"
    else:
        return "nothing"

def find_item(player):
    '''
    encontra um item aleatório.
    '''
    choco_bar = Potion("Chocolate Bar", player.max_hp)
    marshmallow = Potion("Marshmallow", player.max_hp//2)
    candy = Potion("Candy", player.max_hp//4)
    return choices([choco_bar, marshmallow, candy], weights=[1, 5, 94])[0]
    

def find_attack():
    '''
    encontra um novo ataque aleatório.
    '''
    common = choice([Attack("Sugar Rush", 2, 1, 0, 'common'), Attack("Candy Cane Strike", 3, 1, 0, 'common')])
    rare = choice([Attack("Sticky Sugar", 4, 2, 0, 'rare'), Attack("Coffee Strike", 5, 2, 0, 'rare')])
    epic = choice([Attack("Caramel Crush", 6, 3, 0, 'epic'), Attack("Chocolate Bomb", 7, 3, 0, 'epic')])
    mythic = choice([Attack("Marshmallow Meteor", 8, 4, 0, 'mythic'), Attack("Chocolate Tsunami", 9, 4, 0, 'mythic')])

    get_category = choices([common, rare, epic, mythic], weights=[95, 4, 0.9, 0.1])[0]
    return get_category
    