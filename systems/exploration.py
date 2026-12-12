from random import randint, choices
from entities.character import BaseCharacter
from entities.attack import Attack
from items.potion import Potion


def find_enemy():
    '''
    encontra um inimigo aleatório.
    '''
    return BaseCharacter("Salted Toffee", 11, [Attack("Salt Drop", 1, 1, 0)], "enemy")

def explore(player):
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
    else:
        return find_enemy()

def generate_event():
    '''
    gera um evento aleatório.
    '''
    random_event = randint(0, 2)
    if random_event == 0:
        return "enemy"
    elif random_event == 1:
        return "item"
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
    pass