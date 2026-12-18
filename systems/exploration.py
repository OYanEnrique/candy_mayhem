from random import randint, choices, choice
from entities.character import BaseCharacter
from entities.attack import Attack
from items.potion import Potion



def find_enemy(level):
    '''
    encontra um inimigo aleatório.
    '''
    return BaseCharacter("Salted Toffee", 5+2 * (level-1), [Attack("Salt Drop", 1+(level - 1) // 2, 1, 0)], "enemy")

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
        return find_enemy(level)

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
    