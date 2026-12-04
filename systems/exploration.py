from random import randint
from entities.character import BaseCharacter
from entities.attack import Attack
def explore():
    '''
    solicita uma exploração.
    '''
    return find_enemy()

def generate_event():
    '''
    gera um evento aleatório.
    '''
    pass

def find_enemy():
    '''
    encontra um inimigo aleatório.
    '''
    if randint(0, 1) == 0:
        return BaseCharacter("Salted Toffee", 10, [Attack("Salt Drop", 1, 1, 0)], "enemy")
    else:
        return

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