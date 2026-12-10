from random import randint
from entities.character import BaseCharacter
from entities.attack import Attack


def find_enemy():
    '''
    encontra um inimigo aleatório.
    '''
    return BaseCharacter("Salted Toffee", 11, [Attack("Salt Drop", 1, 1, 0)], "enemy")

def explore():
    '''
    solicita uma exploração.
    '''
    if generate_event() == "nothing":
        print("Nenhum inimigo encontrado. Continue explorando.")
        return
    else:
        return find_enemy()

def generate_event():
    '''
    gera um evento aleatório.
    '''
    random_event = randint(0, 1)
    if random_event == 0:
        return "enemy"
    else:
        return "nothing"

def find_item():
    '''
    encontra um item aleatório.
    '''
    pass

def find_attack():
    '''
    encontra um novo ataque aleatório.
    '''
    pass